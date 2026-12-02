---
author: Yin
---

# Transverse-count expansion for the cyclic Laurent normality problem

This development draft concerns [A0002](../tasks/Yin_T_A0002_v1.md#contract) and the [selected Laurent-family question](../strategies/Yin_S_A0010.md#current-allocation).
It uses the accepted [C_A0374 v1 decision](../claims/Yin_C_A0374_v1.md#decision-reviewed-sharp-cyclic-separation).
The new component calculations and broader three-transverse return pass below still require independent review; no larger-family normality theorem is asserted here.

## The exact expansion

Put \(R=\mathbb C[c,c^{-1}]\), let \(P\in R\) be an arbitrary finite two-sided Laurent polynomial, and let \(W\) be an arbitrary complex linear combination of the twelve transverse generators.
Write \(D=P+W\), \(P^\#(z)=\sum_n\overline{P_n}z^{-n}\), so \(P^*=P^\#(c)\).
Define
\[
 H_1=[P,W^*]+[W,P^*],\qquad H_2=[W,W^*],
              \qquad \mathcal P=\operatorname{ad}_P,
              \quad\mathcal W=\operatorname{ad}_W.
\]
The cyclic terms commute, so \([D,D^*]=H_1+H_2\).
The complete triple equation is
\[
 \begin{split}
 E=\operatorname{ad}_D^3(D^*)&=E_1+E_2+E_3+E_4,\\
 E_1&=\mathcal P^2H_1,\\
 E_2&=\mathcal P^2H_2+(\mathcal P\mathcal W+\mathcal W\mathcal P)H_1,\\
 E_3&=(\mathcal P\mathcal W+\mathcal W\mathcal P)H_2+\mathcal W^2H_1,\\
 E_4&=\mathcal W^2H_2.
 \end{split}                                                     \tag{1}
\]
The index counts occurrences of transverse factors in this expansion, before group equalities are collected.
It is not a grading of the actual group algebra: different \(E_j\) can contribute to the same group label.
Consequently \(E=0\) does not by itself imply any individual \(E_j=0\).

## The one-transverse term in six free Laurent bimodules

For a positive transverse representative \(r\in\{a,b,d,e,f,g\}\), use the map
\[
              x^iy^j\longmapsto c^i r c^j.
\]
The trivial cyclic stabilizers in the accepted separation theorem make this an injective identification of its component with \(\mathbb C[x^{\pm1},y^{\pm1}]\).
Different representatives lie in different double cosets, detected by \(\psi\).
Write \(w_r,v_r\) for the component polynomials of \(W,W^*\), respectively.
With capitals denoting inverse letters, they are

| r | \(w_r\) | \(v_r\) |
| --- | --- | --- |
| \(a\) | \(z_a+z_B y\) | \(\overline{z_A}+\overline{z_b}y\) |
| \(b\) | \(z_b+z_A x\) | \(\overline{z_B}+\overline{z_a}x\) |
| \(d\) | \(z_d+z_G x\) | \(\overline{z_D}+\overline{z_g}x\) |
| \(e\) | \(z_e+z_F x\) | \(\overline{z_E}+\overline{z_f}x\) |
| \(f\) | \(z_f+z_E y\) | \(\overline{z_F}+\overline{z_e}y\) |
| \(g\) | \(z_g+z_D y\) | \(\overline{z_G}+\overline{z_d}y\) |

These formulas use exactly \(A=cb,B=ac,D=gc,E=fc,F=ce,G=cd\).
Define \(\Delta P=P(x)-P(y)\) and \(\Delta P^\#=P^\#(x)-P^\#(y)\).
Direct left and right multiplication gives
\[
             (H_1)_r=\Delta P\,v_r-\Delta P^\#\,w_r,
 \qquad
             (E_1)_r=(\Delta P)^2
                          (\Delta P\,v_r-\Delta P^\#\,w_r).    \tag{2}
\]
If \(P\) is nonconstant, \(\Delta P\ne0\), and the Laurent polynomial ring is a domain.
Thus \(E_1=0\) is equivalent to \(H_1=0\) on these components.
Applying that cancellation to the full equation is not justified until the projected contributions of \(E_2,E_3,E_4\) are handled.

## Two transverse factors: exact use of the sharp cutoff

Let \(\Pi\) be the coefficient projection onto
\[
              C\ \cup\!\bigcup_{r\in S_\perp}CrC,
                     \qquad C=\langle c\rangle.
\]
It commutes with left and right multiplication by \(R\), because its target is a union of cyclic double cosets.
For transverse letters \(p,q\) and any Laurent polynomial \(F\), the accepted separation theorem gives the exact identity
\[
               \Pi(pF(c)q)=\sum_{n=-2}^{2}F_n\Pi(pc^nq).       \tag{3}
\]
The same holds for projection onto any one component.
External cyclic factors can be kept outside this formula.

Every term of \(E_2\) in (1) is a linear combination of expressions with two transverse factors, external cyclic multipliers, and a single internal Laurent factor.
The possible internal factors belong to
\[
                        1,\ P,\ P^\#,\ P^2,\ PP^\#.
\]
Therefore (3), together with the actual small-exponent table, computes \(\Pi E_2\) exactly using a fixed set of coefficient extractions.
The external cyclic factors remain intact and can have arbitrarily large degrees.
In particular (3) does not justify replacing \(P\) itself by its coefficients at exponents \(-2,\ldots,2\).
For instance \((PP^\#)_0=\sum_n|P_n|^2\) depends on every coefficient of \(P\), and \((P^2)_0\) can receive products of arbitrarily distant opposite exponents.
One must form these internal products before extracting their five relevant coefficients.

## Three and four transverse factors remain in the equation

The term \(E_4=\operatorname{ad}_W^3(W^*)\) has only the fixed twelve-letter input, so it is a finite actual group-ring expression.
It need not vanish: the full equation is not the hypothesis of the already proved twelve-letter normality theorem with \(D=W\).
Its coefficient arrays can be reused from the fixed native calculation, but not set equal to zero.

Every term of \(E_3\) contains three transverse factors and one occurrence of \(P\) or \(P^\#\).
When that Laurent factor is external, projection reduces to a fixed three-letter product followed by its external multiplier.
The genuinely new patterns are
\[
                        p c^n q r,
                  \qquad p q c^n r,\qquad p,q,r\in S_\perp.    \tag{4}
\]
The second family is the inverse of a member of the first, with inverse letters and exponent \(-n\).
These patterns occur in the actual expansion, not as optional stronger hypotheses.

If the adjacent product \(qr\) lies in \(C\), then \(pc^nqr\) lies in a single-transverse double coset for every \(n\); these infinite returns must be retained exactly.
If \(qr=c^a t c^b\) for one transverse representative \(t\), then
\[
                         pc^nqr=pc^{n+a}t c^b,
\]
and the two-transverse cutoff applies only to the shifted exponent \(n+a\).
These two cases are controlled by C374's complete small-exponent table after the explicit inverse-letter conversion, not by deleting the term.

The remaining minimal pattern has
\[
              v=qr\notin C\ \cup\!\bigcup_{t\in S_\perp}CtC,
                      \qquad pc^n v.                            \tag{5}
\]
The accepted C374 result has no assertion for this endpoint \(v\), which is a product of two transverse letters rather than one.
The exact next structural subquestion is to determine, for this fixed finite set of actual products \(v\) and all \(p\in S_\perp\), the integer exponents and target coordinates for which
\[
                   pc^n v\in C\ \cup\!\bigcup_{t\in S_\perp}CtC.\tag{6}
\]
An answer must cover all \(n\in\mathbb Z\), retaining any infinite families rather than assuming a uniform cutoff.
It must also retain the cyclic target exponents, because those determine interference with the extremal Laurent coefficients in (2).
A finite exponent sample, a count of returned double cosets, or the two-transverse theorem alone does not provide that information.

A concrete smallest uncovered family is
\[
                         b c^n a^2,\qquad n\in\mathbb Z.
\]
The positive-endpoint zero-exponent table in the accepted separation theorem places \(a^2\) outside the target union.
Its product with \(b\) cannot therefore be reduced using the already controlled adjacent-product cases.
Since \(\psi(b)+2\psi(a)=6=\psi(a)\), its only possible returning component is \(CaC\).
The exact remaining word question for this family is
\[
       \text{which }(n,i,j)\in\mathbb Z^3\text{ satisfy }
                         bc^n a^2=c^i a c^j?                    \tag{7}
\]
It is a real contribution to inspect: the part of \(E_3\) containing \(P^*\) is \(\operatorname{ad}_W^3(P^*)\), and its term \(3WP^*W^2\) includes
\(3z_bz_a^2\overline{P_{-n}}\,bc^na^2\).
This identifies an occurrence before collection, not an assertion that the coefficient survives cancellation with the other terms of that commutator.
The full expansion, including those other terms, must be retained when using any answer to (7).
The accepted classification of (7) still leaves the other members of (6); it does not replace their quantifiers.

## Current conclusion and the next decision

Equations (1)--(3) give the full transverse-count decomposition and an exact finite return rule for \(E_2\), using the accepted separation theorem.
They do not yet yield coefficient peeling, normality for \(P(c)+W\), or a uniform remaining Laurent degree.
The missing structural input is precisely the returning three-transverse pattern (5)--(6); the fixed \(E_4\) contribution must then be included in any extremal comparison.
The next investigation should decide that finite set of all-integer exponent families, preserving both the actual words and the cyclic target coordinates.
It should not replace arbitrary \(P\) by a bounded-degree assumption or launch an enlarged word-ball or Groebner search.

## The first three-transverse family has exactly one return

The complete all-integer classification of the singled-out family is now fixed and independently accepted in [C374 v2](../claims/Yin_C_A0374_v2.md#decision-reviewed-unique-three-transverse-return):
\[
 bc^na^2=c^iac^j\quad\Longleftrightarrow\quad(n,i,j)=(0,-1,0).
\]
Its responsible argument retains the separate positive and negative proofs, finite target bounds, complete native evidence and the restriction to this one family.
The broader component expansion and bounded all-family return pass in this draft remain development material requiring independent inspection.

## The complete three-transverse return setup and the bounded first pass

This continuation treats every signed pattern \(pc^nqr\) from (4), retaining the actual infinite return families.
It completes the stated finite first pass, but not the full return classification: the exact unresolved parameter classes are specified below and in the native output.
The accepted [C374 decision](../claims/Yin_C_A0374_v1.md#decision-reviewed-sharp-cyclic-separation) is used at its actual all-integer two-transverse scope.

### Signed conversion with all shifts retained

For every signed transverse letter \(s\), write
\[
 s=c^{l_s}s_0c^{r_s},\qquad
 s_0\in\{a,b,d,e,f,g\},\qquad l_s,r_s\in\{0,1\}.
\]
For a positive letter both exponents are zero; for inverses use exactly
\[
 A=cb,\quad B=ac,\quad D=gc,\quad E=fc,\quad F=ce,\quad G=cd.
\]
Then the original word is
\[
 pc^nqr=c^{l_p}\,p_0c^Nq_0c^mr_0\,c^{r_r},
 \qquad N=n+r_p+l_q,\quad m=r_q+l_r\in\{0,1,2\}.                \tag{14}
\]
Neither the shift of \(N\) nor the two external factors may be discarded when recording target coordinates.
If the middle word returns as \(c^i t c^j\), the original target is \(c^{l_p+i}t c^{j+r_r}\); if it returns as \(c^k\), the original exponent is \(l_p+k+r_r\).
The uniform positive-shape set has \(6^3\cdot3=648\) members.
It includes every signed input through (14), and may include shapes not needed by a particular choice of signs.

### Right blocks already settled by C374

There are 108 right blocks \(q_0c^mr_0\), with \(m=0,1,2\).
The complete accepted table has 33 hits: six are cyclic and 27 are single-transverse; the other 75 blocks are outside the target union.
Consequently:

* Six cyclic right blocks, combined with six left letters, give 36 genuine all-integer return families.
  If the block is \(c^a\), then \(p_0c^N(q_0c^mr_0)=p_0c^{N+a}\) for every \(N\), with target coordinates \((0,p_0,N+a)\).
* Twenty-seven single-transverse right blocks give 162 shapes completely handled by C374.
  If the block is \(c^a t c^b\), apply the complete signed two-transverse classification to \(p_0c^{N+a}t\), then add \(b\) to the target's right cyclic coordinate.
  Only \(|N+a|\le2\) can return; negative shifted exponents are treated by inversion and the displayed signed conversion, not omitted.
* The remaining 75 right blocks give exactly 450 shapes requiring a new all-\(N\) analysis.

The native program retains the 36 all-integer formulas and complete finite lists for the 162 other controlled shapes.
Those 162 shapes have 162 finite returns in total: 27 have none, 108 have one, and 27 have two.
These are complete lists by composition of accepted group identities and the accepted cutoff, not by an exponent sample.

### Matrix and norm counts for the remaining 450 shapes

Fix positive \(p,q,r\), \(m\in\{0,1,2\}\), with the right block outside the target union.
In the same splitting basis put
\[
 M_N=L_pQ^NL_qQ^mL_r.
\]
Let \(\gamma\in\mathbb F_8^\times\) be the product of the three letter constants.
The character forces a cyclic target when \(\gamma=1\), and otherwise forces the unique positive representative \(t\) with constant \(\gamma\).
Set \(\delta=\operatorname{Tr}_{\mathbb F_8/\mathbb F_2}(\gamma)\) in the transverse case.

For \(N\ge0\), a transverse target has the form
\[
 M_N=(1+s)^hQ^iL_tQ^j,
                        \qquad3h+i+j=N+m+2.                    \tag{15}
\]
At the three cyclic zero places its off-diagonal category valuations \((h,\ell,r')=(h,h+i,h+j)\) therefore satisfy
\[
 N+m+2=h+\ell+r',\qquad
                   N\le2(\ell+r')+\delta-m-2.                 \tag{16}
\]
The second inequality follows from the nonnegative diagonal valuation \(\ell+r'-h+\delta\).
It is valid even when \(h\) is invisible in a finite jet.

For \(N=-k<0\), first form the polynomial matrix
\[
 \widetilde M_k=(1+s)^kM_{-k}
    =L_p\operatorname{diag}((d_1d_2)^k,(d_2d_0)^k,(d_0d_1)^k)L_qQ^mL_r.
\]
Writing \(H=h+k\) gives instead
\[
 3H+i+j=2k+m+2,
 \quad 2k+m+2=H+L+R,
 \quad 2k\le2(L+R)+\delta-m-2,                                 \tag{17}
\]
where \((H,L,R)=(H,H+i,H+j)\).
The original central exponent is \(h=H-k\).
For a cyclic target the corresponding norm counts are \(3h+i=N+m+3\) and \(3H+i=2k+m+3\), respectively; every off-diagonal entry must vanish.

### Why the finite jet ranges apply to all parameters

For \(N\ge3\), every entry of \(Q^N\), modulo the third power of the local parameter, depends only on \(N\bmod12\), by the accepted two-transverse periodicity proof in C374 v1.
The fixed factors \(L_p,L_q,Q^m,L_r\) preserve that dependence.
For \(k\ge3\) in the cleared negative matrix, two diagonal channels vanish modulo the third power, while the other is \((1+z+z^2)^k\).
The latter depends only on \(k\bmod4\) modulo \(z^3\), because its fourth power is one modulo \(z^3\).
Thus twelve positive and four negative residue classes per shape are a proved covering range for these jets.
They do not give a bound for a category whose entire second-order jet vanishes.

The [new native first pass](../computations/programs/Yin_J_A0005/cyclic_e3_return_probe.py) therefore constructs exactly \(450(12+4)=7200\) jet records.
It keeps every entry and labels an invisible category only as valuation at least three.
Visible unequal valuations within one target category exclude that target.
When all categories are visible, the norm equalities (16) or (17) prescribe the only possible exponent magnitude.
When only the central category is invisible but both side categories are visible, the second inequalities give a finite upper bound.
Only such proved finite candidate exponents are sent to exhaustive original-word checks.
Every other residue class is retained as unresolved.

### Finite target coordinates are bounded before word checks

For a candidate exponent \(N\), put \(b_N=N\) if \(N\ge0\), and \(b_N=-2N\) if \(N<0\), using the cleared matrix in the second case.
In a transverse target let \(K=b_N+m+2\).
Polynomial-entry and diagonal valuations give exactly the finite necessary range
\[
 0\le h_0\le\lfloor(K+\delta)/2\rfloor,
 \quad-h_0\le i\le K-2h_0,
 \quad j=K-3h_0-i.                                             \tag{18}
\]
For a cyclic target put \(K=b_N+m+3\), and use
\[
             0\le h_0\le\lfloor K/2\rfloor,
                           \quad i=K-3h_0.                     \tag{19}
\]
The normalizer compares all targets in these ranges for every candidate.
The base exponents \(-2,-1,0,1,2\) are also checked exhaustively for every shape through (18)--(19).
No larger interval of target coordinates or word-ball search is substituted for these proved bounds.

### Completed scope of this pass

The bounded pass completed in about 5.45 seconds, below its 120-second limit.
It retained 7200 jet records and 2256 finite exponent checks for the 450 remaining shapes.
Those checks found 150 actual returns, with exponent counts
\[
 N=-1:3,\quad N=0:75,\quad N=1:57,\quad N=2:12,\quad N=3:3.
\]
The three returns beyond the base range are
\[
       ac^3de=c^{-1}f,\qquad
       fc^3bd=c^{-1}g,\qquad
       gc^3eb=c^{-1}a.                                         \tag{20}
\]
These are actual group-word equalities checked against the complete normalizer.
They do not supply a coefficientwise normality deduction.

All parameter classes close for 282 of the 450 shapes; their complete return lists contain 81 of those finite returns.
The other 168 shapes have 69 verified finite returns but also contain unresolved all-parameter classes.
Together with the 198 shapes controlled by C374, the pass therefore gives a complete classification for 480 of the 648 positive shapes.
It does not give a complete classification for the other 168.

### Exact remaining parameter classes

There are 387 unresolved classes: 243 positive residue classes modulo 12 and 144 negative magnitude classes modulo 4.
Every one has a single-transverse target; no cyclic-target class remains unresolved in this pass.
In each unresolved class the central category and one side category are visible, while the other side has valuation at least three.
The invisible category is not assumed bounded and is not declared zero.

The native output records the actual shape, sign, residue, period, minimum parameter, target representative, and both target coordinates as affine functions of the exponent magnitude.
These formulas follow directly from the norm count.
For example, if the positive visible values are \(h,\ell\), then
\[
       i=\ell-h,\qquad j=N+m+2-3h-i,
                      \qquad h+j\ge3.                          \tag{21}
\]
If the visible side is \(r'\), fix \(j=r'-h\) and solve for \(i\) instead.
For a negative magnitude \(k\), replace \(N\) in the count by \(2k\), use the visible cleared exponent \(H\), and keep original central exponent \(H-k\).
Thus these are precise one-integer-parameter word equations, not unrestricted searches over two unknown target exponents.

For a concrete remaining class, the shape \((p,q,m,r)=(a,a,1,f)\) with positive \(N\equiv3\) or \(9\pmod {12}\), \(N\ge3\), can return only if
\[
                         ac^Nacf=gc^{N+3}.                      \tag{22}
\]
The current second-order test does not decide (22) throughout that parameter set.
The negative classes of that shape have their separate recorded cleared-normalization constraints.
No sampled value of (22) is used to assert either an infinite family or its exclusion.

The output's `complete_bounded_pass` status means only that the fixed finite data range was processed; its separate `unresolved` array retains every one of the 387 classes.
There is no full-E3 return theorem or Laurent-normality conclusion from this pass.
The next step, beyond this bounded unit, would have to resolve those specific affine-coordinate word families or supply an additional uniform structural restriction.
No increase of jet order, word range or nonlinear solver was performed to turn the present unknown classes into apparent exclusions.


## Exact matrix-entry reduction proposed for the remaining affine classes

The remaining classes have one affine target exponent and one fixed target exponent.
This permits a further algebraic reduction without increasing the jet order.
The following identities have been checked directly in the development context, but have not yet been applied exhaustively to the 387 recorded classes or independently reviewed.
The current unfinished count is unchanged.

For one such class put
\[
 A=L_p,\qquad B=L_qQ^mL_r,\qquad D_t=L_t,\qquad S=1+s=d_0d_1d_2.
\]
All matrices here lie in the explicitly split matrix algebra over \(\mathbb F_{64}(x)\).
Their inverses are defined there because they represent products of group generators.
The matrices and all constant exponents below are fixed by the shape and the recorded residue class.
They do not depend on the remaining integer parameter.

For positive \(N\), the projective scalar exponent \(h_0\) is visible and fixed.
If the target coordinates are \(i=N+b,j=j_0\), the proposed equality is equivalent to
\[
 Q^{-N}AQ^N=T,\qquad
 T=S^{h_0}Q^bD_tQ^{j_0}B^{-1}.                    \tag{23}
\]
If instead \(i=i_0,j=N+b\), it is equivalent to
\[
 Q^NBQ^{-N}=T,\qquad
 T=S^{h_0}A^{-1}Q^{i_0}D_tQ^b.                   \tag{24}
\]
Both equivalences follow by multiplying the original ordered matrix equality on the indicated left and right sides.
No fixed matrix is commuted through \(Q\).

For negative \(N=-k\), keep the visible cleared exponent \(H_0\), so the original scalar exponent is \(H_0-k\).
If \(i=2k+b,j=j_0\), the correct equivalence is
\[
 (SQ^{-2})^k A Q^{-k}=T,\qquad
 T=S^{H_0}Q^bD_tQ^{j_0}B^{-1}.                   \tag{25}
\]
If \(i=i_0,j=2k+b\), it is
\[
 Q^{-k} B(SQ^{-2})^k=T,\qquad
 T=S^{H_0}A^{-1}Q^{i_0}D_tQ^b.                  \tag{26}
\]
The scalar \(S\) is central in this matrix algebra.
These formulas retain the factor introduced by clearing negative powers; using the positive conjugation formula would lose it.

Each matrix entry of the left sides of (23)--(26) is one fixed rational function times a power of another fixed rational function.
For row \(u\) and column \(v\), the respective parameter-dependent factors are
\[
 (d_v/d_u)^N,\qquad (d_u/d_v)^N,\qquad
 (S/(d_u^2d_v))^k,\qquad (S/(d_ud_v^2))^k.        \tag{27}
\]
The fixed coefficient is respectively \(A_{uv},B_{uv},A_{uv},B_{uv}\).
For (23) and (25), choose an off-diagonal entry of \(A\); it is a nonzero constant by the accepted transverse splitting calculation.
Its factor in (27) has a nonzero valuation at a cyclic zero place.
For (26), any nonzero entry of \(B\) has a nonconstant displayed factor: when \(u=v\) it is \(S/d_u^3\), and otherwise it is a ratio of two distinct \(d\)'s.
Thus a cyclic zero place with nonzero factor valuation can always be chosen.

Whenever a selected entry has nonzero fixed coefficient \(C_{uv}\) and factor \(R(x)\), its equality to \(T_{uv}\) implies
\[
 t=\frac{\operatorname{ord}_{d_j}(T_{uv})-
          \operatorname{ord}_{d_j}(C_{uv})}
         {\operatorname{ord}_{d_j}(R)},           \tag{28}
\]
where \(t=N\) or \(k\) and the denominator is nonzero.
If \(T_{uv}=0\), that class has no solution.
Otherwise every order in (28) is an order of a fixed rational function, calculable exactly by polynomial factors rather than by a truncated jet.
At most one integer candidate remains for that class.
It must satisfy the recorded lower bound, sign and residue, and then be checked against the complete original-group normalizer and the actual target coordinates.
The necessary entry equation alone is not sufficient for a group equality.

The only extra branch is (24) when every off-diagonal entry of \(B\) is identically zero.
Then \(B\) commutes with \(Q\), and the matrix equation reduces to the parameter-independent equality \(B=T\).
An exact check yields either the whole recorded parameter class or none of it.
This possible infinite family must be retained, not ruled out from the absence of an off-diagonal entry.
If \(B\) has a nonzero off-diagonal entry, (28) applies to it just as above.

This reduces the next pass to exact fixed rational-function valuations and finitely many original-word checks, with the diagonal branch treated separately.
It is not a report that any of those checks have run or that the 387 classes have been resolved.
The existing complete_bounded_pass output and its unresolved list remain the current finite evidence.
