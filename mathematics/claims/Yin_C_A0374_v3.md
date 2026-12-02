---
author: Yin
---

# Complete cyclic return classification for three transverse factors

## Statement

Use the actual Gardam group and the seven-triangle presentation of [C105 v2](Yin_C_A0105_v2.md#identifying-the-seven-triangle-presentation).
Put
\[
 T=\{a,b,d,e,f,g\},\qquad S_\perp=T\cup T^{-1},\qquad
 C=\langle c\rangle,\qquad
 \mathcal U=C\ \cup\!\bigcup_{t\in T}CtC.
\]
A transverse target is recorded as \((i,t,j)\), meaning \(c^itc^j\); a cyclic target is recorded as \((k,\varnothing,0)\), meaning \(c^k\).
These coordinates are unique by the distinct-double-coset and trivial-stabilizer conclusions of [C374 v1](Yin_C_A0374_v1.md#statement).

The classification below covers every
\[
                  p c^N q c^m r,\qquad
       p,q,r\in T,\quad m\in\{0,1,2\},\quad N\in\mathbb Z.    \tag{1}
\]
Of its 648 fixed shapes \((p,q,m,r)\), exactly 36 return to \(\mathcal U\) for all integers \(N\), 285 have nonempty finite return sets, and 327 never return.
The all-integer families are precisely those with cyclic right block:
\[
 \begin{array}{c|c|c}
 m&(q,r)&q c^m r\\\hline
 0&(b,a),(d,g),(e,f)&c^{-1}\\
 1&(a,b),(f,e),(g,d)&1.
 \end{array}                                                    \tag{2}
\]
For any \(p\in T\), their targets are respectively \((0,p,N-1)\) and \((0,p,N)\).

The complete finite table has 312 entries: 258 shapes have one return and 27 have two.
Their parameter counts are
\[
 N=-2:6,\quad-1:18,\quad0:135,\quad1:102,\quad2:39,\quad3:12.
\]
Of the finite returns, 285 are single-transverse, with exact coordinate extrema
\[
                         -2\le i\le2,\qquad-3\le j\le2,
\]
and 27 are cyclic, with exponent \(0,-1,-2\) occurring 15, 6 and 6 times.
Every finite table item, including its original shape, parameter and target coordinates, is supplied by the fully specified exact native certificate under [reproduction](#finite-tables-and-reproduction); the counts do not replace that table.

Every signed word \(pc^nqr\), \(p,q,r\in S_\perp\), is classified by the explicit signed substitution below.
Among the 1728 signed triples there are 216 all-integer families, 888 triples with nonempty finite return sets, and 624 without returns.
The finite signed table has 996 entries, all with \(-3\le n\le3\).
Its 888 transverse entries satisfy \(-2\le i\le3\), \(-3\le j\le3\); its 108 cyclic entries have exponents between \(-2\) and \(2\).
The signed all-integer families have constant left coordinate \(0\) or \(1\) and right coordinate \(n+\beta\), with the exact representatives and offsets retained in the certificate.

The inverse transformation classifies the other placement \(pq c^n r\), preserving the inverse-representative shifts.
These are group-support and target-coordinate assertions.
They do not assert independence or separate vanishing of the corresponding terms in a complex commutator equation, normality of an arbitrary \(P(c)+W\), or completion of [A0002](../tasks/Yin_T_A0002_v1.md#contract).
The characteristic-two matrix model is used through its faithful projective group representation, not as a complex group-algebra embedding.

## Argument

### Signed conversion and the controlled right blocks

For a signed letter \(s\), write \(s=c^{l_s}s_0c^{r_s}\), with \(s_0\in T\), \(l_s,r_s\in\{0,1\}\).
Positive letters have both exponents zero, and capitals denote inverses in the exact rules
\[
 A=cb,\quad B=ac,\quad D=gc,\quad E=fc,\quad F=ce,\quad G=cd.
\]
Thus
\[
 pc^nqr=c^{l_p}\,p_0c^Nq_0c^mr_0\,c^{r_r},
        \qquad N=n+r_p+l_q,\quad m=r_q+l_r.                     \tag{3}
\]
A transverse middle target \((i,t,j)\) becomes \((l_p+i,t,j+r_r)\); a cyclic middle exponent \(k\) becomes \(l_p+k+r_r\).
This covers all signed inputs by the 648 shapes in (1), without asserting that every shape is needed by each choice of signs.

There are 108 right blocks \(q c^m r\).
The complete [C374 v1 small-exponent table](Yin_C_A0374_v1.md#complete-small-exponent-representatives) has 33 hits: the six cyclic blocks in (2), and 27 single-transverse blocks.
The cyclic blocks give exactly 36 shapes and their all-integer targets in the statement.
If a right block is \(c^a t c^b\), apply C374 v1 to \(pc^{N+a}t\), then add \(b\) to the target's right coordinate.
Its cutoff requires \(|N+a|\le2\); inversion and the same signed conversion handle negative shifted exponents.
This completely classifies another 162 shapes, with 162 finite returns: 27 shapes have none, 108 have one, and 27 have two.
The remaining 75 right blocks are outside \(\mathcal U\), leaving exactly 450 shapes.

### Explicit splitting matrices and fixed character target

Use the faithful projective model of [C108](Yin_C_A0108_v1.md#statement), with center \(\mathbb F_2(s)\), \(X^3=s\), and positive letters represented by \(X+\alpha\).
For the letters \(a,b,d,e,f,g\), the exponents of \(\theta\) in \(\alpha\) are \((4,3,5,6,1,2)\), where \(\theta^3+\theta+1=0\).
Extend the splitting field to \(\mathbb F_{64}(x)\), with \(x^3=s\), and choose \(\omega^2+\omega+1=0\).
Put
\[
 d_i=1+\omega^ix,\quad Q=\operatorname{diag}(d_0,d_1,d_2),
                  \quad S=1+s=d_0d_1d_2.
\]
The explicit split letter matrix is
\[
 (L_\alpha)_{ij}=\delta_{ij}\omega^ix+
      \alpha+\alpha^4\omega^{i-j}+\alpha^2\omega^{2(i-j)}.       \tag{4}
\]
Conjugating the original companion matrix of \(X\) by \(\operatorname{diag}(x^2,x,1)\), then using Fourier eigenvectors \((1,\omega^{-j},\omega^{-2j})^{\mathsf T}\), proves (4), as in [C374 v1](Yin_C_A0374_v1.md#the-splitting-matrices-at-the-three-cyclic-zero-places).
Every transverse off-diagonal constant is nonzero.
A zero would, on the basis \(1,\omega\) over \(\mathbb F_8\), force \(\alpha=\alpha^2\), contrary to \(\alpha\ne0,1\).
The diagonal constant is \(\operatorname{Tr}_{\mathbb F_8/\mathbb F_2}(\alpha)\in\{0,1\}\).

For a fixed shape put
\[
             A=L_p,\qquad B=L_qQ^mL_r,\qquad M_N=AQ^NB.
\]
The character \(\psi\) forces the target: if the product \(\gamma\) of the three letter constants is one, only a cyclic target is possible; otherwise the transverse representative is the unique \(t\in T\) with constant \(\gamma\).
Write \(D_t=L_t\) and \(\delta=\operatorname{Tr}(\gamma)\) in the latter case.

### Norm counts and valuation bounds, with negative powers cleared

For \(N\ge0\), a transverse target equality is
\[
                 AQ^NB=S^hQ^iD_tQ^j,
                         \qquad3h+i+j=N+m+2.                  \tag{5}
\]
Reduced norms force the scalar cube to be the indicated power of \(S\), and unique factorization in \(\mathbb F_2(s)\) makes the scalar precisely \(S^h\), with integral \(h\).
At the zero place of \(d_a\), the target's off-diagonal entries have three category valuations:
\[
 \begin{array}{c|c}
 \text{row and column both different from }a &h\\
 \text{row }a,\ \text{column different from }a&\ell=h+i\\
 \text{column }a,\ \text{row different from }a&r'=h+j.
 \end{array}
\]
There are two entries per category at each of the three places, all with that exact valuation.
The diagonal valuation at \((a,a)\) is \(\ell+r'-h+\delta\).
Since the left side is polynomial, these are nonnegative, giving
\[
 N+m+2=h+\ell+r',\qquad
                  N\le2(\ell+r')+\delta-m-2.                   \tag{6}
\]

For \(N=-k<0\), first clear the center:
\[
 S^kM_{-k}=A\operatorname{diag}((d_1d_2)^k,(d_2d_0)^k,(d_0d_1)^k)B.
\]
With \(H=h+k\), the correct target count is
\[
 3H+i+j=2k+m+2,
 \quad2k+m+2=H+L+R,
 \quad2k\le2(L+R)+\delta-m-2,                                  \tag{7}
\]
where \((H,L,R)=(H,H+i,H+j)\).
The original scalar exponent is \(h=H-k\).
Cyclic targets instead have counts \(3h+i=N+m+3\) and \(3H+i=2k+m+3\); all their off-diagonal entries must vanish.

For a fixed exponent put \(b_N=N\) if \(N\ge0\), and \(b_N=-2N\) otherwise.
For a transverse target let \(K=b_N+m+2\).
The polynomial-entry and diagonal inequalities give the finite necessary target range
\[
 0\le h_0\le\lfloor(K+\delta)/2\rfloor,
 \quad-h_0\le i\le K-2h_0,
 \quad j=K-3h_0-i.                                             \tag{8}
\]
For a cyclic target let \(K=b_N+m+3\) and use
\[
                 0\le h_0\le\lfloor K/2\rfloor,
                              \quad i=K-3h_0.                  \tag{9}
\]
These ranges are established before any finite normal-form search.

### Finite jets and their exact all-parameter scope

At \(d_a=z\), one has \(d_i=1+\omega^{i-a}+\omega^{i-a}z\).
For \(N\ge3\), the \(a\)-th channel is zero modulo \(z^3\), while each other channel has a nonzero constant of order three.
The binomial coefficients through degree two depend only on \(N\bmod4\), and the constant powers only on \(N\bmod3\).
Thus the positive jets depend only on \(N\bmod12\) throughout this range.
For negative magnitude \(k\ge3\) after clearing, two channels vanish modulo \(z^3\), and the remaining channel is \((1+z+z^2)^k\), depending only on \(k\bmod4\) modulo \(z^3\).
Fixed multiplication by \(A,B\) preserves these facts.
No periodicity or upper bound for an invisible higher valuation is inferred.

The [finite return program](../computations/programs/Yin_J_A0005/cyclic_e3_return_probe.py) therefore constructs exactly \(450(12+4)=7200\) records covering all signs and residues of the 450 shapes.
Every retained local entry is an exact three-coefficient polynomial over \(\mathbb F_{64}\).
A first nonzero coefficient at order at most two gives the exact order; a zero jet means only order at least three.
Unequal visible category valuations exclude a target.
If all three category values are visible, (6) or (7) fixes its only possible exponent.
If only the central category is invisible, the side values in the second inequalities give a finite upper bound.
Every such permitted exponent, and all five base exponents \(-2,-1,0,1,2\), is checked in the complete original-group normalizer against every target allowed by (8)--(9).

The certificate contains 2256 finite exponent checks: 2250 base checks and six further checks supplied by those bounds.
They give 150 returns for the 450 shapes, distributed as
\[
 N=-1:3,\quad0:75,\quad1:57,\quad2:12,\quad3:3.
\]
The three beyond the base range are
\[
             ac^3de=c^{-1}f,\quad fc^3bd=c^{-1}g,
                              \quad gc^3eb=c^{-1}a.             \tag{10}
\]
Exactly 387 jet classes require an additional argument: 243 positive and 144 negative, all with transverse targets.
In each, the central category and one side category are visible and the other side has order at least three.
The norm equation therefore makes one target exponent fixed and the other affine in \(N\), or in \(2k\) after negative normalization.
If the visible central and side orders are \(h,a\), and the parameter is \(t=N\) or \(k\) with slope \(d=1\) or \(2\), respectively, the hidden target exponent is \(dt+m+2-2h-a\).
Its category order includes the extra central order \(h\), so the lower bound is
\[
       t\ge\max\!\left(3,\left\lceil
                    \frac{3-(m+2-h-a)}d\right\rceil\right).
\]
The recorded residue remains a separate necessary condition.
The exact shape, sign, residue, lower bound and affine coordinates of every such class are retained as input to the next finite calculation.

### Fixed-entry equations for every affine class

For positive \(N\), write the visible scalar exponent as \(h_0\).
If \(i=N+b,j=j_0\), multiplying (5) on its actual sides gives
\[
 Q^{-N}AQ^N=T_L,
             \quad T_L=S^{h_0}Q^bD_tQ^{j_0}B^{-1}.              \tag{11}
\]
If \(i=i_0,j=N+b\), it gives
\[
 Q^NBQ^{-N}=T_R,
             \quad T_R=S^{h_0}A^{-1}Q^{i_0}D_tQ^b.              \tag{12}
\]
For negative \(N=-k\), keep the fixed cleared exponent \(H_0\), so the original scalar exponent is \(H_0-k\).
The two cases \(i=2k+b,j=j_0\) and \(i=i_0,j=2k+b\) give respectively
\[
 (SQ^{-2})^kAQ^{-k}=T_L,
             \quad T_L=S^{H_0}Q^bD_tQ^{j_0}B^{-1},              \tag{13}
\]
\[
 Q^{-k}B(SQ^{-2})^k=T_R,
             \quad T_R=S^{H_0}A^{-1}Q^{i_0}D_tQ^b.              \tag{14}
\]
For (11), right-multiply by \(B^{-1}\) and left-multiply by \(Q^{-N}\).
For (12), left-multiply by \(A^{-1}\) and right-multiply by \(Q^{-N}\).
For (13), right-multiply by \(B^{-1}\) and left-multiply by \(S^kQ^{-2k}\); for (14), left-multiply by \(A^{-1}\) and right-multiply by \(Q^{-2k}S^k\).
Only the scalar \(S\) is commuted across fixed matrices.

At entry \((u,v)\), the parameter factors in the four cases are
\[
 (d_v/d_u)^N,\quad(d_u/d_v)^N,\quad
 (S/(d_u^2d_v))^k,\quad(S/(d_ud_v^2))^k,                        \tag{15}
\]
with fixed coefficient respectively \(A_{uv},B_{uv},A_{uv},B_{uv}\).
For (11) and (13), use a nonzero off-diagonal entry of \(A\).
For (14), every nonzero entry of \(B\) has a nonconstant factor: on the diagonal its divisor is \((-2,1,1)\) up to permutation, and off the diagonal it is a ratio of two distinct \(d_i\)'s.
For (12), use a nonzero off-diagonal entry of \(B\) when one exists.
The cyclic divisor vectors are
\[
 -e_u+e_v,\quad e_u-e_v,\quad
 (1,1,1)-2e_u-e_v,\quad(1,1,1)-e_u-2e_v.                        \tag{16}
\]
Choose a zero place where the selected vector is nonzero.
If the fixed target entry is zero, the class has no solution.
Otherwise its exact valuation fixes the only possible parameter:
\[
 t=\frac{\operatorname{ord}_{d_j}(T_{uv})-
              \operatorname{ord}_{d_j}(C_{uv})}
             {\operatorname{ord}_{d_j}(R_{uv})},                \tag{17}
\]
where \(t=N\) or \(k\), \(C_{uv}\ne0\) is the fixed coefficient and \(R_{uv}\) the indicated factor.
It must be an integer satisfying the actual lower bound and residue, and its original-group target is then checked by the complete normalizer.
The necessary entry equation alone is not used as a sufficient group equality.

If \(B\) in (12) is exactly diagonal, conjugation does nothing and the whole class is decided by the full rational matrix equality \(B=T_R\).
Equality gives the entire parameter family; inequality excludes it.
This branch cannot be discarded merely because an off-diagonal entry is unavailable.

### Exact rational arithmetic and complete certificate outcomes

The [exact resolver](../computations/programs/Yin_J_A0005/cyclic_e3_exact_entry_resolution.py) constructs full polynomials over \(\mathbb F_{64}\), not higher-order jets.
It verifies both adjugate products for every used letter and right block:
\[
       A\operatorname{adj}A=\operatorname{adj}A\,A=SI,
       \qquad B\operatorname{adj}B=\operatorname{adj}B\,B=S^{m+2}I.
\]
Every selected entry of \(T\) is retained as \(F(x)S^e d_\ell^b\), with full polynomial \(F\), exact integer exponents and the specified cyclic factor.
For (11),(13), its numerator sum is formed from
\(\sum_z(D_t)_{uz}(\operatorname{adj}B)_{zv}d_z^{j_0}\), with outside exponent \(h_0-(m+2)+\min(j_0,0)\) of \(S\) and outside factor \(d_u^b\).
For (12),(14), use \(\sum_z(\operatorname{adj}A)_{uz}(D_t)_{zv}d_z^{i_0}\), outside exponent \(h_0-1+\min(i_0,0)\), and factor \(d_v^b\).
Here \(h_0=H_0\) in the negative formulas.
To clear a negative internal exponent \(e_0\), replace \(d_z^{e_0}\) by \((S/d_z)^{-e_0}\) in the sum and put \(S^{e_0}\) outside.
Repeated exact division of \(F\) and \(C_{uv}\) by the monic linear factor at the selected place computes their full orders.
Zero polynomials are detected exactly.

The 387 classes consist of 153 uses of (11), 90 of (12), 24 of (13), and 120 of (14).
In every one of the 90 positive-right classes, the exact polynomial matrix \(B\) has a nonzero off-diagonal entry; the diagonal whole-matrix branch adds no family.
The complete outcomes are 366 exclusions by the necessary parameter's range or residue, 18 exclusions by a zero fixed target entry, and the following three rejected original-word candidates:

| Shape \((p,q,m,r)\), N | Left normal form | Necessary target | Target normal form |
| --- | --- | --- | --- |
| \((a,d,2,f),3\) | `beccf` | \(c^3bc\) | `ccfD` |
| \((f,b,2,g),3\) | `edccg` | \(c^3ec\) | `ccgB` |
| \((g,e,2,a),3\) | `dbcca` | \(c^3dc\) | `ccaE` |

Hence none of the affine classes gives an additional return.
All 387 have exact certificates; no valuation remains invisible and no parameter family is left unprocessed.
The largest selected fixed numerator degree in this finite certificate is ten, but no degree-ten truncation is used.

### Finite tables and reproduction

The complete mathematical tables are the exact arrays `complete_finite_returns` and `accepted_all_integer_families` in the resolver output; their entries specify the shape, parameter and all target coordinates.
The arrays `signed_finite_returns`, `signed_all_integer_families`, and `signed_shapes_without_returns` supply the complete signed form.
Every array is reproducible from the two native programs and their unchanged pure field and normal-form dependencies in J_A0005:

~~~text
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_e3_return_probe.py
python -B mathematics/computations/programs/Yin_J_A0005/cyclic_e3_exact_entry_resolution.py
~~~

The [J documentation](../computations/programs/Yin_J_A0005/readme.md#exact-rational-entry-resolution-of-the-e3-affine-classes) specifies the standard-library runtime, explicit generated-input dependency, actual-J-relative outputs, and 120-second cooperative limits.
The resolver reads the preserved 7200 records, re-extracts their recorded valuation bounds, reconstructs the norm decisions and affine coordinates, and confirms exact coverage of the 450 shapes and all sign/residue classes.
It reconstructs the required set of 2256 finite-check keys and reruns every stored original-word comparison, recovering exactly the 150 hits above.
It also checks the 162 C374-controlled finite returns and every finite signed substitution in the original group.
The fixed letter/right-block matrices, their adjugates, each exact selected numerator, divisor order, necessary parameter and decision are retained with the table.
Generated outputs are replaceable; the native programs preserve all necessary reproduction data and methods.
These reconstruction checks are computational evidence, not an independent review by their developer.

Combining the 162 controlled finite returns with the 150 returns of the 450 shapes gives all 312 finite entries.
No such shape is one of the 36 all-integer families.
The full shape partition is therefore \(36+285+327=648\), with the counts and coordinate extrema in the statement obtained from the complete table, not a sampled subset.

### Signed tables, infinite coordinates and the opposite placement

Applying (3) to all signed triples yields 216 all-integer families, 888 triples with nonempty finite return sets and 624 with none.
The 996 finite signed entries have parameter counts
\[
 n=-3:9,\quad-2:48,\quad-1:210,\quad0:474,
                       \quad1:174,\quad2:69,\quad3:12.
\]
There are 888 single-transverse and 108 cyclic finite entries.
The cyclic exponents \(-2,-1,0,1,2\) occur respectively 3, 24, 54, 21 and 6 times.
The signed all-integer formulas have target \((i,t,n+\beta)\), with \(t\) retained for each actual family and the following coordinate multiplicities:
\[
 \begin{array}{c|rrrrrrr}
 (i,\beta)&(0,0)&(0,-1)&(0,1)&(1,0)&(1,-1)&(1,1)&(0,2)\\\hline
 \text{families}&81&18&54&36&9&9&9.
 \end{array}
\]
For the placement \(pq c^n r\), take its inverse \(r^{-1}c^{-n}q^{-1}p^{-1}\), use the same signed table, then invert the target.
If \(t^{-1}=c^l t_0c^r\), the inverse of \((i,t,j)\) has coordinates \((l-j,t_0,r-i)\); cyclic exponents are simply negated.
Thus the classification preserves the coordinates needed to collect the actual three-transverse contributions of a Laurent commutator expansion.
It does not make different contributions independent or remove the genuine-adjoint coefficient equations.

## Assessment history

### Decision complete-return-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T05:02 |
| status | open |
| reason | The complete all-parameter return classification and exact native certificates are fixed for independent mathematical and program inspection; no acceptance is selected yet. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All 648 canonical shapes and every integer parameter, all signed triples, complete finite coordinates and genuine infinite families. |
| argument | [Argument](#argument) | Signed conversion, accepted right-block reduction, all-parameter jet coverage, correct positive/negative norm counts, exact-entry closure of all affine classes, complete finite target checks and reproduction. |
| dependency | [Accepted two-transverse classification](Yin_C_A0374_v1.md#decision-reviewed-sharp-cyclic-separation) | Exact cyclic stabilizers, six distinct double cosets, complete small-exponent table and all-integer cutoff used for the 198 controlled shapes. |
| dependency | [Actual group word problem](Yin_C_A0105_v2.md#decision-exact-balls) | Exact group equalities and distinctness through the complete normalizer, without a bounded unique-product premise. |
| dependency | [Faithful skew model](Yin_C_A0108_v1.md#decision-skew-triangle-model) | The actual projective group representation, its center, generator constants and character; no complex algebra embedding is inferred. |
| dependency | [Complete finite return program](../computations/programs/Yin_J_A0005/cyclic_e3_return_probe.py) | The accepted literal table, 7200 exact residue records and every finite comparison with proved bounds. |
| dependency | [Exact entry resolver](../computations/programs/Yin_J_A0005/cyclic_e3_exact_entry_resolution.py) | Full rational orders, all 387 exact exclusions, source reconciliation and complete canonical/signed tables. |

### Decision reviewed-complete-three-transverse-returns

| Field | Value |
| --- | --- |
| date | 2026-12-02T05:24 |
| status | proved |
| reason | Independent whole-proof and native inspection, followed by a separate independent review of the corrected hidden-category lower bound, covers every integer parameter and the complete canonical and signed return tables. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All 648 canonical shapes and every integer parameter, all signed triples, complete finite coordinates and genuine infinite families. |
| argument | [Argument](#argument) | Signed conversion, accepted right-block reduction, all-parameter jet coverage, correct positive/negative norm counts, exact-entry closure of all affine classes, complete finite target checks and reproduction. |
| dependency | [Accepted two-transverse classification](Yin_C_A0374_v1.md#decision-reviewed-sharp-cyclic-separation) | Exact cyclic stabilizers, six distinct double cosets, complete small-exponent table and all-integer cutoff used for the 198 controlled shapes. |
| dependency | [Actual group word problem](Yin_C_A0105_v2.md#decision-exact-balls) | Exact group equalities and distinctness through the complete normalizer, without a bounded unique-product premise. |
| dependency | [Faithful skew model](Yin_C_A0108_v1.md#decision-skew-triangle-model) | The actual projective group representation, its center, generator constants and character; no complex algebra embedding is inferred. |
| dependency | [Complete finite return program](../computations/programs/Yin_J_A0005/cyclic_e3_return_probe.py) | The accepted literal table, 7200 exact residue records and every finite comparison with proved bounds. |
| dependency | [Exact entry resolver](../computations/programs/Yin_J_A0005/cyclic_e3_exact_entry_resolution.py) | Full rational orders, all 387 exact exclusions, source reconciliation and complete canonical/signed tables. |
| review | [Whole independent verified scope](../audits/reviews/Yin_R_A0295_v1.md#verified-scope) | All unchanged algebraic reductions, finite coverage, exact arithmetic and canonical/signed classifications, with the original native lower-bound gap expressly excluded from this finding. |
| review | [Independent repair and complete reconnection](../audits/reviews/Yin_R_A0296_v1.md#targeted-repair-finding) | Corrected category bound, all 387 domains and 42 affected records, complete fresh independent reproduction, exact declared inputs and composition with the earlier verified scope covering the whole current statement and argument. |

## Current assessment

[Selected decision](#decision-reviewed-complete-three-transverse-returns)
