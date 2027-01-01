---
author: Yin
---

# Uniform lower bounds for pairs of translates in C2956

## Finding

At 2027-01-01T20:51 UTC an isolated agent acting for Yin independently checked the entire statement and argument of [C2956 v1](../../claims/Yin_C_A2956_v1.md#statement) in the working copy.
The reviewer had no part in the construction and received the fixed mathematics, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the indicated mathematical inputs without development discussion, author defenses or prior findings on this proof.
The argument establishes (2)–(4) and both finite-column assertions in the stated generality.
I found no mathematical gap or missing source at the checked interfaces.
Determinant class for the square selections leaves determinant class for the original matrix open and does not resolve the contract.

### Construction and quantitative bounds

The proper-subalphabet argument in [C2929](../../claims/Yin_C_A2929_v1.md#generators-in-an-amalgam) excludes every conjugate of a nonzero power of either chosen letter from the edge subgroup on its side.
Thus each power fixes just its free vertex in the [amalgam tree](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction).
For a conjugator outside that vertex group the two fixed vertices are distinct, and nonzero alternating syllables turn the joining segment without backtracking as in [C2953](../../claims/Yin_C_A2953_v1.md#commutators).
For a conjugator inside the free vertex group but outside the cyclic subgroup, removing the initial and final powers of the chosen letter leaves a word starting and ending in other letters, which prevents cancellation across nonzero intervening powers.
This verifies the example for (1), including when the other vertex group has torsion.

The twelve substitutions have positive total sign and ordered product \(\ell a^2b^2b^{-2}a^{-2}=\ell\).
In the adjoint, rows \(6,5\) use the even labels \(d_{12},d_{10}\) and preceding odd labels \(d_{11},d_9\), giving the two pairs \(1,a^{-1}\).
Rows \(8,7\) give \(1,b^{-1}\) in the same order.
The path pivots are group units and all internal variables belong to disjoint paths of fixed length.
Sharing the old endpoints costs at most their degree three.

In \(D_1\), subtracting row four from row three and bringing rows three and five to the front gives diagonal determinants \(-(2+z)\) and \(2+z\) with an odd permutation.
In the first cofactor the forced entries leave equal rows.
Every row has an identity incidence, including row five with two such edges.
The first two matched pairs have identity connecting paths via column four and row four, and \(d_2,d_3,d_4\) are identities.
Their two walks can therefore be based at the same row with the required labels.
There are at most \(37n\) rows before completion and at most one deficit per row, hence \(m_1\le222n\).

The \(3m_1\) separate copies supplied by [C2954](../../claims/Yin_C_A2954_v1.md#statement) add \(3m_1l\) rows and separate even parallel edges.
Their connected interiors and port distance give simplicity, cubic degrees and the claimed girth.
The fixed inside path changes a row-to-row transport through a column to \(u_2a^d a^{-d}u_1^{-1}=u_2u_1^{-1}\).
Thus the old generating walks survive and every new fiber is reachable.
The distance to the two walks before the last substitution is absolutely bounded, and traversing a substituted edge costs at most \(2l+1\) steps.
With the [summed regular trace and left action](../../claims/Yin_C_A1483_v1.md#graphs-and-traces), the four-regular tree estimate works on every right coset of the free subgroup.
For walk length bound \(R\), the total energy cost is at most \(R(2R)2\cdot3^{R+1}\) by the visit and degree bounds.
This gives reciprocal gap \(\exp(O(l+1))\) by [C1483](../../claims/Yin_C_A1483_v1.md#the-spectral-gap-at-the-ends), with the other spectral end obtained by bipartite symmetry.

The return coefficients at the two completions are zero and \(F=p(a)q(a)^{-1}\), giving respectively \(A_0\) and \(-A_1F\) since the last input attachments are identities.
The adjoint complement is \(-F^*A_1^*\).
The scalar lower bound used in the reciprocal series follows from the [root product estimate](../../claims/Yin_C_A2954_v1.md#size-of-the-inverses) for \(p,q\) and from \(|2+z|\ge1\) on the circle.
For \(\gamma\) of C2956 the sum of coefficient norms from \(J\) onwards is bounded by an absolute constant times \((l+1)\gamma^{-2}e^{-\gamma J/2}\), by retaining half the exponential decay and summing \((j+1)e^{-\gamma j/2}\).
Taking \(J=O(\gamma^{-1}(h+(l+1)^2))\) suffices even after reducing the tolerance by an \(\exp(O((l+1)^2))\) factor.
The Laurent degrees grow only linearly in \(J\), and the cofactors have at most \(3^l\) terms for the last blocks.
The fixed number of simultaneous triangular changes, path substitutions and invertible diagonal factors therefore gives the stated bounds for both changes and both inverses by submultiplicativity and telescoping.
This also gives equivalence of the kernels by a bounded invertible map and preserves bounded invertibility.

### Full stack

Eliminating private residuals controls the old residuals by (6) and the private fields by those residual bounds and the old fields, first for \(x\) and then as needed for \(sx\).
For \(Y\) the second old input after the final elimination is \(Fsy\), with no exchange of \(F\) and \(s\).
Outside \(\langle a\rangle\) one removes \(P\) only on the two equations with \(t=a^{\pm1}\), where it commutes with both coefficients.
For a nonidentity power of \(a\), freeness gives \(s\notin\langle b\rangle\) and \(Ps=sP\), so the \(b^{\pm1}\) equations act on \(Pu,sPu\).

With ordinary residuals \(r_i=v_i+tv_{i+1}\) and translated residuals \(r'_i=sv_i+tsv_{i+1}\), one has \(Lv_{i+1}=r'_i-sr_i\) and \(Ltv_3=Lr_2-Lv_2\).
This controls both required differences with an absolute constant.
Writing \(h=t^{-1}s^{-1}ts\) gives \(L=st(h-1)\).
The change from \(t,s^{-1}ts\) to \(t,h\) is invertible on free generators, and alternating nonzero powers of \(h,t^{-1}ht\) stay reduced in these generators.
The same tree estimate bounds the sum of the two squared differences below by \((4-2\sqrt3)\|v_3\|^2\), independently of \(s\).
One thus controls a variable of \(Pu\) on each path, and the ordinary unitary equations propagate the estimate to the column endpoint for \(Y\) or the row endpoint for \(Y^*\) in at most twelve steps.
All path interiors are disjoint and every old variable occurs.
The private estimates then give \(\|x\|\le K_g\epsilon\), so the sum of squared residuals is at least \(\|x\|^2/(2K_g^2)\).

### Square selections and logarithms

Outside \(\langle a\rangle\) each chosen block is distinct and the identity edge in the adjoint makes the old term cancel under the integral row subtraction.
The permutation matching in \(D\) or \(D^*\) leaves \(L\) on exactly the desired port.
The \(m_1\) extra rows supplement \(3m_1l\) private rows and yield pivots \(-LF\) or \(-LF^*\).
For \(s=a^r\ne e\) there are \(n\) omissions and \(n\) distinct replacement rows.
The marked \(d_{13}=b\) lies in row six, which has two other identity incidences after completion.
The subtraction for \(Y\) leaves only the outgoing port term, so all \(m_1\) columns carry the right factor \(F\) up to sign.
For \(Y^*\) the private row at \(j\) leaves only the term on the old variable because \(s\) commutes with \(D^*\).
Exactly \(m_1-n\) rows then carry the left factor \(-F^*\).
The zero first cofactor removes every first completion correction, even at a missing endpoint equation.
The retained internal equations give unit pivots and reduce each marked variable to a signed group multiple of its own endpoint, once per endpoint in either orientation.

All eliminations use bounded invertibles before the terminal binomials.
The regular law of an infinite-order element is uniform on the circle, so each binomial is injective with full logarithm zero by [C2426](../../claims/Yin_C_A2426_v1.md#logarithms-on-the-translates).
The same integral gives \(\ell(p),\ell(q)\ge0\) and \(\ell(2+z)=\log 2\).
By [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), multiplication adds full logarithms and the shears cost zero.
This uses the general logarithmic ring facts there without a division-ring hypothesis.
The final blocks and extracted factors contribute \((3m_1-j_0)\ell(q)+j_0\ell(p)\), with \(j_0=m_1\) outside the subgroup and the stated orientation-dependent count inside.
Only the latter case retains the \(k_1\) first blocks, contributing \(2k_1\log 2\).
These are (7) and (8) in the summed trace convention.

### Finite-column tests

Over each prime field the determinants and \(p\) remain nonzero by their unit leading coefficients, even for \(2+z\) in characteristic two.
Each acts injectively on finite vectors on the infinite cyclic orbits, as do the binomials and all their adjoints.
For \(Y,Y^*\), the unit path pivots and the [two polynomial eliminations](../../claims/Yin_C_A2930_v1.md#two-polynomial-eliminations) therefore preserve the assumed injections.
The first return vanishes in both orientations, and the last returns agree per column in the forward case or give the adjoint equations after summation and multiplication by \(q^*\).

For the first selection, \(Lw_{j'}=0\) forces the chosen return to vanish, whence the adjugate forces each old variable to vanish through \(p\) or \(p^*\).
In the adjoint test all unchosen blocks vanish by the determinant.
The unique chosen identity attachment at each old variable then sets \(u_{i'}=0\), forcing the extra field to vanish through \(p^*L^*\) or \(pL^*\).
For the second selection, \(B_0\) and its adjoint have the finite injections by the zero return calculation and the integral path changes with terminal pivots \(Lu\) for signed units \(u\).
There is no use of rational inverses over the prime fields.

For the forward selection let \(C\) duplicate column values over their incident edges, so \(XC=B_0\).
The relation \(q(w_\alpha)_j=-p x_{c(\alpha)}\) gives a common return per column killed by \(B_0\), and the adjoint test gives \(-p^*C^*X^*y=0\).
For the selection from \(Y^*\), the retained sums instead give \(-p^*RA_1^*x=0\) alongside \(J_0x=0\).
In its adjoint the common returns vanish on omitted columns and give \(A_1R^*v+J_0^*z=B_0^*(v,z)=0\).
In each test injectivity first kills the indicated fields and the polynomial relations then kill every remaining field.
Full column rank at every prime is equivalent to integral left inverses on all touched finite arrays by the [Smith factor criterion](../../claims/Yin_C_A2930_v1.md#finite-vectors-and-common-input-slots).

### Singular comparison and scope

The subtractions use distinct retained rows, and every remaining change acts in a bounded number of stages with bounded attachment degrees.
Consequently one can compare to the stabilized binomials in both directions with factors \(K_g=\exp(O((l+1)^2))\), without inverting a binomial.
The [product inequalities](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) used in [C1483](../../claims/Yin_C_A1483_v1.md#matrix-comparison) apply directly to these square operators and the inverse changes.
The proportion of binomials is at least \(1/(222(1+3l))\), and the circle mass \(2\arcsin(v/2)/\pi\) is comparable to \(v\) up to one.
At \(u/K_g\) these copies supply the lower bound, while at \(K_gu\ge1\) the whole normalized mass suffices for the upper bound.
Right multiplication by the inverse first translate reduces a distinct pair to the stated test by a unitary permutation, preserving also the finite injections.

This review uses the cited upstream results at their indicated mathematical interfaces.
It does not re-audit their complete proofs or the underlying literature, and uses no prior review as evidence for C2956.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2956 v1 statement](../../claims/Yin_C_A2956_v1.md#statement) | All graph and group hypotheses, both orientations, all distinct translates, finite-column tests, effective constants and normalization. |
| [Finding](#finding) | [C2956 v1 argument](../../claims/Yin_C_A2956_v1.md#argument) | Entire proof including the construction, quantitative estimates, full stack, square selections, logarithms and every prime-field kernel test. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of the result for this Task. |
| [Finding](#finding) | [C2929 v1 amalgam](../../claims/Yin_C_A2929_v1.md#generators-in-an-amalgam) | Free vertex group and edge subgroup exclusion. |
| [Finding](#finding) | [C399 v2 tree facts](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) | Stabilizers and nonbacktracking in the amalgam tree. |
| [Finding](#finding) | [C2953 v1 commutators](../../claims/Yin_C_A2953_v1.md#commutators) | Freeness for both letters in the indicated examples. |
| [Finding](#finding) | [C2953 v1 row choices](../../claims/Yin_C_A2953_v1.md#selecting-the-rows) | Orientation and port choices checked with the changed paths and blocks. |
| [Finding](#finding) | [C2954 v1 statement](../../claims/Yin_C_A2954_v1.md#statement) | Final graph, matching, ports, polynomial leading coefficients and circle nonvanishing. |
| [Finding](#finding) | [C2954 v1 bounds](../../claims/Yin_C_A2954_v1.md#size-of-the-inverses) | Lower and upper bounds in the reciprocal series. |
| [Finding](#finding) | [C2930 v1 argument](../../claims/Yin_C_A2930_v1.md#argument) | Smith factors, modified first block, connectivity and both polynomial eliminations. |
| [Finding](#finding) | [C1483 v1 conventions](../../claims/Yin_C_A1483_v1.md#graphs-and-traces) | Left actions, graph fibers and summed regular trace. |
| [Finding](#finding) | [C1483 v1 argument](../../claims/Yin_C_A1483_v1.md#argument) | Path elimination, free tree gap, walk comparison and singular comparison. |
| [Finding](#finding) | [C1311 v1 product comparison](../../claims/Yin_C_A1311_v1.md#elementary-comparisons-and-minimality) | Low projections under bounded invertible changes. |
| [Finding](#finding) | [C2426 v1 circle formula](../../claims/Yin_C_A2426_v1.md#logarithms-on-the-translates) | Mean logarithms of the binomials and integral polynomials. |
| [Finding](#finding) | [C513 v1 multiplicativity](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Ordinary logarithms, triangular shears and the injective convention. |
