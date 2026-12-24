---
author: Yin
---
# A free commutator of one kernel coordinate detects integer ranks

Take one diagonal entry of a kernel projection and subtract a free conjugate of it.
Complex strong Atiyah is equivalent to finiteness of the integral of the negative logarithm for these differences, even testing only injective differences.
If the rank assertion holds, every nonzero difference has bounded spectral density.
At failure, an injective difference can have a divergent integral.
On one fixed finitely presented torsion-free group the uniform test detects rank continuity as well.

I developed this result on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines [C1607](Yin_C_A1607_v1.md#statement) with the [half projection of C1394](Yin_C_A1394_v1.md#an-actual-half-projection) and the [injective integral systems of C1396](Yin_C_A1396_v1.md#statement).
Here the input equations are integral.
The commutator itself is a bounded operator in the regular closure.

## Statement

For a discrete group \(J\), a rectangular matrix \(A\) over \(\mathbb ZJ\) and an input coordinate \(j\), put
\[
 P=\pi_{\ker A},\qquad X=P_{jj},\qquad
                  D=X-uXu^*\quad\text{in }\mathcal N(J*\langle u\rangle),
\]
where \(u\) generates a fresh infinite cyclic group.
Right multiplication by \(u\) gives the commutator \([X,u]\) with the same singular distribution.
Use the group trace \(\tau\), summed on matrix diagonals.
For an operator \(Y\) put \(p_Y(t,z)=\tau\mathbf1_{[0,t]}(|Y-z|)\) and \(b_Y(t)=p_Y(t,0)-p_Y(0,0)\).

Fix a finitely presented torsion-free group \(U\) containing all countably generated recursively presented torsion-free groups as in [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
Use either row.

| Groups for complex strong Atiyah | Groups \(J\) for the tests |
| --- | --- |
| All torsion-free groups | All finitely generated torsion-free groups |
| All finitely presented torsion-free groups | Just \(U\) |

Fix any \(q>1-10^{-9}\).
The following are equivalent.

1. In the indicated class every matrix over the complex group ring has integer regular rank.
2. Whenever \(X\) is nonconstant there is a finite \(L\) with
   \[
                    p_D(t,z)\le Lt\qquad(t>0,\ z\in\mathbb C).       \tag{1}
   \]
3. Whenever \(D\) is injective one has
   \[
                   \int_{(0,1]}|\log t|^q\,d\mu_{|D|}(t)<\infty .    \tag{2}
   \]

In (1), nonconstant means outside \(\mathbb C1\).
Since \(D\) is selfadjoint, (1) is equivalent to a bounded Lebesgue density for its spectral measure, with a possible change of constant.
If condition 1 fails, for every fixed \(0<\gamma<10^{-9}\) there is one test with
\[
    \tau\mathbf1_{\{0\}}(X)=1/2,\qquad
    D\text{ injective},\qquad b_D(e^{-v})\ge c v^{-1+\gamma}           \tag{3}
\]
for some \(c>0\) and all sufficiently large \(v\).

### The uniform version

On \(J=U\) consider the following three conditions.

* The rank assertion holds on finitely presented torsion-free groups **and** every fixed complex word matrix has continuous rank on torsion-free marked groups of each finite marking length.
* Condition 2 holds with \(L\) uniform at each fixed pair of sizes and bound on the total absolute coefficient sum of \(A\).
* Condition 3 holds with the moments uniformly bounded at those same complexities.

These are equivalent.
In the first condition one can equally require the rank assertion on all torsion-free groups.
Thus the uniform test implies [A0003](../tasks/Yin_T_A0003_v3.md#contract) by [C1604](Yin_C_A1604_v1.md#all-coordinates-and-all-actions).
No bound on all integral matrices is deduced from this test.

## Argument

### Below a half

For any bounded free pair \(Z_1,Z_2\), suppose that for fixed \(r>0,\ 0<\delta\le1\),
\[
          p_{Z_1}(r,z_1)+p_{Z_2}(r,z_2)\le1-\delta
                            \quad (z_1,z_2\in\mathbb C).
\]
Then
\[
                  p_{Z_1+Z_2}(t,z)\le16t/(r\delta).                 \tag{4}
\]
Indeed use the resolvent calculation in [C1607 (5)–(6)](Yin_C_A1607_v1.md#the-two-columns-of-the-resolvent) after absorbing \(z\) in one input.
Take \(s=t\), giving \(h\ge p_{Z_1+Z_2}(t,z)/(2t)\).
The two masses at the centers from (6) at radius \(r/2\) sum to at least \(1-8/(rh)\), by \(\sum v_j/a\ge1\) and \(v_j/a\le1\).
This gives (4).

By normal form \(X,uXu^*\) are free, since the two conjugate copies of \(J\) generate a free product.
Under condition 1 every \(X-z\) has rank zero or one.
Indeed \(P=1-A^\dagger A\) is obtained by regular operations, and [C837](Yin_C_A0837_v1.md#the-algebraic-operations) computes the rank of the expression by a difference of two original ranks.
For nonconstant \(X\) the spectral measure on \([0,1]\) is therefore atomless.
Some \(r>0\) gives \(p_X(r,z)\le1/4\) for all \(z\), since a sequence of shrinking intervals of larger mass would yield an atom at a limit of their centers.
Apply (4) with \(\delta=1/2\) to \(X,-uXu^*\).
This proves condition 2.
Absolute continuity with bounded density follows by covering by intervals, and the converse by integration over intervals.
An injective \(D\) requires nonconstant \(X\), so condition 2 implies condition 3 even for every \(q>0\), by layer integration.

Suppose now that rank continuity and the rank assertion on finite presentations both hold.
By [C1604](Yin_C_A1604_v1.md#all-coordinates-and-all-actions) the rank assertion holds on all torsion-free groups.
At bounded complexity, mark every group label of the test as a generator of the support subgroup and pass to a subsequence with the same formal matrix, coordinate and a limiting torsion-free marked group.
There are only finitely many formal patterns.
Passage to a subgroup containing the labels preserves the spectral data by right cosets, and compactness follows by diagonal selection on word equalities.
The moments of \(X\) converge to those on the limiting group by [C837](Yin_C_A0837_v1.md#convergence-and-the-choice-of-alphabet), since the marked moments and all matrix ranks converge.
A sequence of nonconstant \(X\)'s cannot have a constant limiting evaluation \(\lambda\).
The ranks of \(X-\lambda\) also converge by the fixed graph systems of C837 and would drop from one to zero.
Thus any failed uniform choice of \(r\) would give a nonconstant limiting evaluation with an atom of mass at least \(1/4\), by weak convergence and closed intervals about a limiting center.
This proves the two uniform conclusions in the forward direction.

### A coordinate of prescribed support

Now suppose condition 1 fails.
Use [C1394 at central order one](Yin_C_A1394_v1.md#an-actual-half-projection) to obtain a scalar projection \(p\) of trace \(1/2\) by regular expressions over the rational group ring of a finitely generated torsion-free group \(K\).
In the finite presentation case use specifically its [recursively presented construction](Yin_C_A1394_v1.md#a-recursively-presented-choice-without-computing-the-dimension), so \(K\) can be taken recursively presented even if the dimension in that argument is not computable.
By [C1396](Yin_C_A1396_v1.md#statement) there is an injective positive integral matrix \(T\) of size \(n\) on a finitely generated torsion-free group \(H\), finitely presented in the second case, with
\[
                        b_T(e^{-v})\ge a v^{-1+\gamma}              \tag{5}
\]
for all sufficiently large \(v\), where \(a>0\).
Use \(K\times H\), with product trace.
In the second case embed this group in \(U\), which preserves every calculation.

By the [graph construction of C837](Yin_C_A0837_v1.md#the-algebraic-operations) there are finite integral equations with a designated coordinate \(x\) whose possible values on affiliated solutions are exactly \(p\mathcal U\), where \(\mathcal U\) denotes the affiliated algebra.
Indeed, encode \(x=p y\) with \(y\) unrestricted.
In the relative inverse step \(d=C^\dagger v\) use \(d=C^*w,\ C^*(Cd-v)=0\) with a new variable \(w\).
The recursive equations therefore use only rational coefficients, which one can clear.
Adjoin the equations
\[
                            T w_i=e_i x,\qquad 1\le i\le n,          \tag{6}
\]
with \(e_i\) standard columns and the \(w_i\) separate new columns.
They leave the possible affiliated \(x\)'s unchanged by injectivity of \(T\) and its affiliated inverse.
Take these combined equations for \(A\), let \(\pi\) select \(x\) and use \(X=\pi P\pi^*\).
The range of \(\pi P\) on affiliated columns is precisely \(p\mathcal U\).
By the relative inverse identity, this says that \(X\) has support \(p\).

### Keeping the small positive values

For \(t>0\) put \(L=\mathbf1_{(t,\infty)}(X)\).
Every vector \(\xi\) in its range has a solution of all the equations with \(x=\xi\), of norm at most \(\|\xi\|/\sqrt t\).
Indeed the solution map \(P\pi^*X^\dagger L\) has squared modulus \(X^\dagger L\).
For a vector in \(L^{\oplus n}\), take the solution for each coordinate and sum the respective \(i\)-th columns \(w_i\) in (6).
This gives a preimage by \(T\) with norm bounded by \(\sqrt{n/t}\) times the norm of the vector.
Consequently \(L^{\oplus n}\) has zero intersection with the projection
\[
           p^{\oplus n}\,\mathbf1_{(0,\sqrt{t/(2n)}]}(T).
\]
Here positivity of \(T\) allows the same spectral test on the output.
The projection in the display has trace \(\tfrac12 b_T(\sqrt{t/(2n)})\) by independence of the two product factors.
Comparison inside \(p^{\oplus n}\) gives
\[
                 n b_X(t)\ge\tfrac12 b_T(\sqrt{t/(2n)}).            \tag{7}
\]

No atom of \(X\) has mass greater than a half since the one at zero has mass exactly a half.
By [C1607 (2)](Yin_C_A1607_v1.md#statement) the free difference \(D\) is injective.
Its mass up to \(2t\) is at least \(2p_X(t,0)-1=2b_X(t)\) by the lower bound there with both translates zero.
Together with (5) and (7) this proves (3).
Choose \(\gamma\) with \(1-\gamma<q\).
Then \(q\int_0^\infty v^{q-1}b_D(e^{-v})\,dv\) diverges.
This proves the individual converse and shows that the uniform moment test requires condition 1 in the second row.

### Loss of continuity

Finally suppose that marked rank continuity fails.
By [C1604 (1)–(2)](Yin_C_A1604_v1.md#a-kernel-of-dimension-one) on \(U\) there is a sequence of bounded complexity with diagonal entries \(X\) of support one and \(\|X\|\to0\).
Pass to \(U\times\langle v\rangle\) with a fresh infinite cyclic direct factor, embedded back in \(U\).
Append one equation \(y=(1+v)x\) with new coordinate \(y\) and \(x\) the selected old coordinate.
The new diagonal at \(x\) is
\[
                     \widetilde X=X(1+|1+v|^2 X)^{-1}.
\]
In fact if \(O\) denotes the map selecting \(x\) on the old kernel then \(OO^*=X\).
The graph of \((1+v)O\) has original-coordinate compression
\((1+O^*|1+v|^2 O)^{-1}\) on that kernel, by the projection formula for a graph.
Multiplication by \(O,O^*\) gives the displayed expression since \(v\) commutes with the old operators.
For every fixed spectral value \(s>0\) of \(X\), the variable \(s/(1+|1+v|^2s)\) has atomless distribution by the Haar law.
Product trace and support one thus make \(\widetilde X\) atomless.
Its free difference is injective by C1607 and has norm at most \(2\|X\|\).
These norms tending to zero contradict the uniform moment test for every \(q>0\).
All sizes and coefficient sums remain bounded, and one can pass to fixed sizes.
This proves the remaining implication.

## Current assessment

[Selected decision](#decision-reviewed-free-coordinate)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T08:09 |
| status | open |
| reason | The critical mass, tracial dimension comparison and uniform converses await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Individual equivalence to complex strong Atiyah in two scopes, uniform equivalence including continuity, and a heavy tail with injective free difference. |
| argument | [Argument](#argument) | Uniform linear mass away from the critical value, graph convergence, a coordinate of half support, separate inverse equations and a diffuse extra equation. |
| dependency | [C1607](Yin_C_A1607_v1.md#decision-reviewed-free-concentration) | Common interior resolvent estimates, exact atom and lower mass at a sum. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Graphs by finite systems, ranks of regular expressions, ranges on affiliated columns and kernel projection convergence. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Half projection at central order one, including recursive presentation using regular expressions. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Injective positive matrix with heavy logarithmic tail from complex rank failure. |
| dependency | [C1604](Yin_C_A1604_v1.md#decision-reviewed-two-coordinate-tests) | Marked continuity, integrality, the consequence for A0003 and collapse in norm for a fully supported coordinate. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed universal finitely presented torsion-free group. |

### Decision reviewed-free-coordinate

| Field | Value |
| --- | --- |
| date | 2026-12-24T08:13 |
| status | proved |
| reason | I accept the equivalences. The inverse equations preserve the allowed coordinate and give a spectral lower bound on its support. The exact half atom permits injectivity of the difference while retaining that lower tail. A diffuse graph entry detects collapse from discontinuity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Individual equivalence to complex strong Atiyah in two scopes, uniform equivalence including continuity, and a heavy tail with injective free difference. |
| argument | [Argument](#argument) | Uniform linear mass away from the critical value, graph convergence, a coordinate of half support, separate inverse equations and a diffuse extra equation. |
| dependency | [C1607](Yin_C_A1607_v1.md#decision-reviewed-free-concentration) | Common interior resolvent estimates, exact atom and lower mass at a sum. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Graphs by finite systems, ranks of regular expressions, ranges on affiliated columns and kernel projection convergence. |
| dependency | [C1394](Yin_C_A1394_v1.md#decision-reviewed-shared-center) | Half projection at central order one, including recursive presentation using regular expressions. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Injective positive matrix with heavy logarithmic tail from complex rank failure. |
| dependency | [C1604](Yin_C_A1604_v1.md#decision-reviewed-two-coordinate-tests) | Marked continuity, integrality, the consequence for A0003 and collapse in norm for a fully supported coordinate. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed universal finitely presented torsion-free group. |
| review | [R1568](../audits/reviews/Yin_R_A1568_v1.md#finding) | Independent verification of the individual and uniform implications, critical half mass, spectral comparisons and all interfaces. |
