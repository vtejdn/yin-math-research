---
author: Yin
---

# Legal coefficient changes for repeated external labels

## Statement

Use the original finite-rank equation, cyclic subgroup field \(B=\mathbb C(h)\), and binomial-unit assumptions of [C193 v2](Yin_C_A0193_v2.md#statement), allowing arbitrary finite rank on \(h\) and at most three external rank-one terms.
For two pairs with the same external label \(g\), take \(c\in C_g=B\cap gBg^{-1}\) and \(\sigma_g(c)=g^{-1}cg\in B\).
The change
\[
(l_1,r_1),(l_2,r_2)\longmapsto(l_1+l_2c,r_1),(l_2,r_2-\sigma_g(c)r_1)
\]
can be compensated by finitely many original \(h\)-boundaries, preserves the detected element, and keeps at most two complex rank-one terms at \(g\).
For the three-plane failure configuration with its first two labels equal to \(g\), form the right \(B\)-linear graph matrix \(\mathsf T\) as in (5) below.
If \(\det_B(\mathsf T-\operatorname{diag}(c,\sigma_g(c)))=0\) for some \(c\in C_g\), the original element lies in \(D_G\), without a division hypothesis on a larger subgroup.
The equation is sufficient; its solvability is not asserted in general.

The explicit finite-tracial model below has every nonzero binomial unit and can match any prescribed finite ball of canonical moments, while two same-label binomial fractions have a difference of kernel trace one half.
It is a noncanonical representation.
The same short difference formula in the actual regular representation of a torsion-free group is always zero or an affiliated unit, so this model is not a counterexample to the original Task.

## Argument

### Original ranks and the allowed coefficients

Use \(G,H=\langle h\rangle,B=\mathbb C(h),U,D_G\) and the binomial-unit assumptions of C193 v2.
Start from an actual finite-rank solution with arbitrary finite complex rank at \(h\) and at most three external rank-one terms.
Before balancing, write its complex tensor identity using
\[
 \delta x=x\otimes1-1\otimes x,\qquad
 \Psi_g(l,r)=lg\otimes r-l\otimes gr
 \quad\text{in }U\otimes_{\mathbb C}U.
\]
Outer multiplication has the convention
\(a(x\otimes y)b=ax\otimes yb\).

Suppose two external terms have the same label \(g\notin H\), with pairs \((l_1,r_1),(l_2,r_2)\).
Set
\[
 C_g=B\cap gBg^{-1},\qquad \sigma_g(c)=g^{-1}cg\in B
 \quad(c\in C_g).                                    \tag{1}
\]
The map \(\sigma_g:C_g\to B\) is a field embedding; it is not asserted to be an automorphism of \(B\).
For \(c\in C_g\), replace the two pairs by
\[
 (l_1+l_2c,r_1),\qquad (l_2,r_2-\sigma_g(c)r_1).       \tag{2}
\]
Their sum of complex tensor boundaries changes by exactly
\[
 l_2g\,\delta(\sigma_g(c))\,r_1
             -l_2\,\delta(c)\,g r_1.                 \tag{3}
\]
Every tensor in (3) is a finite sum of boundaries at the label \(h\).
Consequently (2) is a legal change of the original finite-rank witness after a finite correction of the \(h\)-terms.
It leaves the detected element \(u\) unchanged and keeps at most two complex rank-one terms at the repeated external label.
Zero new factors can be discarded.
No bound on the new rank at \(h\) is claimed or needed.

This differs from an arbitrary \(B\)-linear recombination.
Its two coefficient positions use \(c\) and \(\sigma_g(c)\), respectively, and the original complex tensor identity is restored by actual subgroup terms.

### Proof of the coefficient change

Put \(c'=\sigma_g(c)\), so \(cg=gc'\).
Subtracting the old pair sum from the new one gives
\[
\begin{aligned}
 &\Psi_g(l_2c,r_1)-\Psi_g(l_2,c'r_1)\\
 &\quad=l_2cg\otimes r_1-l_2c\otimes gr_1
             -l_2g\otimes c'r_1+l_2\otimes gc'r_1\\
 &\quad=l_2g(c'\otimes1-1\otimes c')r_1
             -l_2(c\otimes1-1\otimes c)gr_1.
\end{aligned}                                                    \tag{4}
\]
This proves (3) with the actual multiplication order.

For every \(b\in B\), the tensor \(\delta b\) is a finite sum of \(h\)-boundaries.
For \(b=h\) this is \(\Psi_h(1,1)\), and constants contribute zero.
The identities
\[
 \delta(ab)=a\,\delta b+(\delta a)b,\qquad
 \delta(a^{-1})=-a^{-1}(\delta a)a^{-1}
\]
preserve this property under the ring operations and actual inverses defining \(\mathbb C(h)\).
Outer multiplication also preserves the boundary label, since
\(a\Psi_h(l,r)b=\Psi_h(al,rb)\).
Thus (3) can be cancelled by adding finitely many \(h\)-boundaries to the original identity.

After this correction, clear one common left denominator on all first factors and one common right denominator on all second factors as in [C189](../claims/Yin_C_A0189_v1.md#endpoint-spaces).
These are affiliated units and preserve the complex rank of each external simple tensor.
The resulting operators are bounded and of finite complex rank.
Only the number of subgroup terms may have increased.
The two outer fractions may change while representing the same \(u\), as permitted by the original existential criterion.

### A concrete elimination test on the third plane

Assume three external terms remain, the first two have label \(g\), and their balanced first-factor spaces satisfy the necessary failure configuration in C193 v2:
\[
 E_1=l_1A,\quad E_2=l_2A,\quad A=B+gB,\qquad
 E=E_1\oplus E_2,\qquad \dim_B E=4,
\]
with \(E_3\) complementary to each of \(E_1,E_2\).
All dimensions in this section are right \(B\)-dimensions.

The maps \(a\mapsto l_i a\) from \(A\) to \(E_i\) are right \(B\)-isomorphisms by the binomial-unit hypothesis.
There is therefore a unique right \(B\)-linear isomorphism \(T:A\to A\) such that
\[
                     E_3=\{l_1a+l_2T(a):a\in A\}.    \tag{5}
\]
Write \(\mathsf T\in\operatorname{GL}_2(B)\) for its matrix in the right basis \((1,g)\).
For \(c\in C_g\), left multiplication by \(c\) preserves \(A\), because \(cg=g\sigma_g(c)\).
Its matrix in that same basis is
\[
                              \operatorname{diag}(c,\sigma_g(c)).
\]
Hence the condition
\[
          \det_B\!\left(\mathsf T-
                    \operatorname{diag}(c,\sigma_g(c))\right)=0
          \quad\text{for some }c\in C_g              \tag{6}
\]
is an explicit sufficient condition for recovery \(u\in D_G\).

Indeed (6) supplies \(0\ne a\in A\) with \(T(a)=ca\).
The vector
\[
                          v=l_1a+l_2ca
\]
is nonzero, because \(E_1,E_2\) are complementary and \(l_1a\ne0\).
It belongs both to \(E_3\) and to the new first plane
\((l_1+l_2c)A\).
Apply the legal change (2), correcting the \(h\)-terms as above.
If fewer than three nonzero external pairs remain, C193 v1 already recovers \(u\).
Otherwise the new first plane meets the unchanged third plane.
The necessary disjointness theorem in C193 v2 then contradicts \(u\notin D_G\).
Thus the same original element is rational under (6).

No division property of a larger subgroup is assumed in this argument.
The result is a sufficient elimination procedure on an actual witness, not a proof that (6) always has a solution.
It applies also when the third external label equals \(g\).

There is an immediately testable restriction using only constants.
Every \(c=\lambda\in\mathbb C\) lies in \(C_g\), with \(\sigma_g(\lambda)=\lambda\).
Thus a constant eigenvalue of \(\mathsf T\) suffices.
Given its actual rational-function entries, clear denominators in
\(\det(\mathsf T-\lambda I_2)\) and expand the numerator in powers of \(h\).
A common zero of its finitely many coefficient polynomials in \(\lambda\) supplies such a constant.
This is exact polynomial algebra on the given matrix, not a finite numerical eigenvalue test.

The [matrix without a \(B\)-eigenvalue](../claims/Yin_C_A0193_v2.md#repeated-labels-and-a-failed-change-of-coefficients) already shows why one cannot assume that every \(\mathsf T\) has such a root.
That matrix is an obstruction to an abstract eigenvector argument; its realization as a surviving original witness is not established.
For nonconstant \(c\), the unresolved equation is the actual conjugation constraint in (6), not an unrestricted eigenvalue problem over an algebraic extension of \(B\).

### A short tracial countermodel for two fractions of the same label

The following example isolates the weakness of the individual binomial assumptions without using general kernel-projection countermodels.
Its distinction from the regular representation is essential, as in [C140](../claims/Yin_C_A0140_v1.md#statement) and the abelian models in [C100](../claims/Yin_C_A0100_v1.md#statement).

Fix an odd positive integer \(N\).
Let
\[
 \mathcal M=L^\infty(\mathbb T)\oplus L^\infty(\mathbb T^2)
\]
with trace the average of the two Haar integrals.
Write \(z\) for the first circle coordinate and \(s,t\) for the independent second-summand coordinates.
Take the commuting unitaries
\[
                   \widehat h=(z^2,s),\qquad
                   \widehat g=(z^N,t),\qquad B_0=\mathbb C(\widehat h).
\]
They give a faithful representation of the abstract group \(\mathbb Z^2\), because its second summand is the canonical torus representation.
The represented complex group algebra is also injective as an algebra map.
The trace is faithful and normal on \(\mathcal M\), but its pullback to the group algebra is not canonical.

Every nonzero element of \(B_0+\widehat gB_0\) is an affiliated unit.
To verify this, write it as \(b_0(\widehat h)+\widehat g b_1(\widehat h)\).
On the first summand it is
\[
                        b_0(z^2)+z^N b_1(z^2).
\]
This rational function cannot vanish identically unless both \(b_i\) vanish: replacing \(z\) by \(-z\) and using oddness of \(N\) separates its two terms.
It therefore has a Haar-null zero set.
On the second summand, for almost every \(s\), the zero equation specifies at most one value of the independent \(t\), unless both coefficients vanish.
Nonzero rational functions of \(s\) have null zero sets, so this summand is also injective.
The same assertion holds for \(B_0+B_0\widehat g\), since the algebra is commutative.

Now take two non-\(B_0\) fractions of the same label:
\[
       f_1=\widehat g=1^{-1}\widehat g,\qquad
       f_2=\widehat g^{-1}\widehat h^N.
\]
Both have numerator and denominator in \(B_0+\widehat gB_0\), with independent numerator and denominator over \(B_0\).
Their difference is
\[
                    f_1-f_2=(0,\ t-s^Nt^{-1}).
\]
The second component is nonzero almost everywhere, so this is a nonzero nonunit with kernel projection of trace exactly \(1/2\).
Thus the binomial assumptions and the finite tracial framework alone do not force two such fractions to have either zero or unit difference.

This obstruction survives any prescribed finite ball of canonical moments.
For integers \(a,b\),
\[
 \tau(\widehat h^a\widehat g^b)
   =\tfrac12\,\mathbf1_{\{2a+Nb=0\}}
       +\tfrac12\,\mathbf1_{\{a=b=0\}}.              \tag{7}
\]
Since \(N\) is odd, the shortest nonzero integer solution of \(2a+Nb=0\) has
\(|a|+|b|=N+2\).
Choosing \(N+2>R\) gives exact agreement with the regular trace on the symmetric word ball of radius \(R\).
Each individual marked cyclic subgroup has its Haar trace at every power.
At the original nonidentity word \(h^{-N}g^2\), however, the pulled-back trace is \(1/2\), displaying the noncanonical trace explicitly.

### The same short formula in an actual torsion-free group

For actual group elements \(h,g\) in a torsion-free group with the regular representation,
\[
                     g-g^{-1}h^N
                    =g(1-g^{-2}h^N).                \tag{8}
\]
If \(g^2=h^N\), this is zero.
Otherwise \(g^{-2}h^N\) is a nonidentity element of infinite order.
Its regular action on every right coset of its cyclic subgroup is a bilateral shift, so \(1-g^{-2}h^N\) has zero kernel and is an affiliated unit.
Thus (8) is always zero or a unit in the actual group setting.

This calculation does not prove the same dichotomy for arbitrary two binomial fractions.
It shows exactly why the tracial countermodel cannot serve as a torsion-free regular-group counterexample: its first summand makes a nonidentity group word equal one on positive trace.
Canonical cyclic information about that actual word excludes the example, even when the word lies beyond every preassigned moment window.

### Scope of the completed unit

The legal conjugation-coefficient change (2)--(4) preserves the actual external complex rank budget, with a permitted finite correction at \(h\).
The graph-plane condition (6) turns it into a sufficient original-group elimination procedure.
The root condition is not established for every witness; arbitrary coefficients of an algebraic field extension cannot be substituted for an element of \(C_g\).

For every preassigned finite moment window, the two-summand construction gives a model and a difference, both depending on that window, satisfying the individual binomial-unit hypotheses and those canonical moments but failing the difference dichotomy.
Thus no single fixed finite window proves that dichotomy uniformly for this family.
This does not exclude a finite moment check whose window is chosen after the particular expression has been supplied.
It makes no assertion about failure for the canonical representation.
The short-form calculation (8) is a genuine regular-group exclusion and identifies one piece of additional group information that a successful general method must use.

A useful next test on a specified repeated-label witness is to compute its actual \(\mathsf T\), first check the constant-root condition, and then use the true conjugation field \(C_g\) in (6).
If neither yields a coefficient, the obstruction is an explicitly stated rational functional equation attached to that witness.
This unit does not replace that missing solution by a pair-subgroup division assumption or claim unrestricted three-term recovery.
The coefficient-change theorem, conditional elimination and exact model are ready for fixed retention and independent review.


## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:29 |
| status | open |
| reason | This fixed candidate and its precise limitations await independent whole-argument inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The exact proposed result and its scope. |
| argument | [Argument](#argument) | The full derivation and stated limitations. |

### Decision reviewed-legal-changes

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:39 |
| status | proved |
| reason | Independent review verifies the legal original-witness changes, sufficient root condition and exact representation-dependent scope of the model. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Legal repeated-label changes, conditional recovery, the finite-window model and the regular-group short-form exclusion. |
| argument | [Argument](#argument) | Entire argument including actual complex ranks, subgroup compensation, the constrained determinant and the expression-dependent model limitation. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0257_v1.md#legal-change-conditional-elimination-and-exact-model) | Complete final statement and argument; no unrestricted root-solvability or A0003 completion claim. |

## Current assessment

[Selected decision](#decision-reviewed-legal-changes)
