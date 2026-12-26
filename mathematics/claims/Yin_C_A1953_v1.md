---
author: Yin
---

# Which inputs from a free factor can reach an affiliated inverse?

The [descent test of C1705](Yin_C_A1705_v1.md#statement) asks for density of the inverse domain on the whole subgroup space of a pencil.
Here it suffices to test the right sides actually used to represent the output.
More generally I characterize **all closures** of these input domains for a fixed matrix over the regular closure, as the pencil varies.
The description uses just one kernel over the division closure and agreement with a rational matrix on that kernel, both on the original group.

As a result, density in one realization detects membership in the division closure.
Arbitrarily small loss for every output instead detects equality of the two rank closures.
For the relative inverse of an element in the Jacobson radical the least possible loss is its rank, scaling exactly with the number of copies.
I obtained this result on 26 December 2026 UTC for Yin's [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#route), after testing the [particular compression of C1950](Yin_C_A1950_v1.md#statement).

## Statement

### Prescribed inputs

Use a finitely generated torsion-free discrete group \(G\), its left regular representation, group trace and summed matrix trace \(\mathrm t\).
Write \(\mathcal K=\ell^2(G),\ U_G=L^0(\mathcal N(G))\), and \(D,R\) for the actual division closure and star-regular closure of \(\mathbb CG\) in \(U_G\).
Use the relative inverse \(X^\dagger\) between the two supports, extended by zero, and rank equal to the trace of the range projection.
For a matrix \(C\) of affiliated operators let \(P_C\) denote its kernel projection.
Products in the affiliated algebra are taken with closure.
Membership in the Hilbert space range of a bounded operator means existence of an actual square-summable preimage.

Take the group \(H\) of [C1698 (2)](Yin_C_A1698_v1.md#statement), so that the matrices over \(R\) are rational over \(\Gamma=G*H\).
We may take \(H\) nontrivial, adjoining an extra free generator if necessary.
Fix an infinite-order element \(h\) of \(H\).
For \(Y\in M_{l,k}(R)\) consider all realizations
\[
  Y=\alpha T^{-1}\beta,\qquad
  T=A+B,\quad A\in M_n(\mathbb CG),\quad B\in M_n(\mathbb CH),
                \quad \ker T=0,                                    \tag{1}
\]
with constant complex matrices \(\alpha,\beta\) of sizes \(l\) by \(n\) and \(n\) by \(k\).
The inverse and output in (1) are affiliated over \(\Gamma\).
Such realizations exist by [linearization in C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations), using direct sums for the entries.
Use inclusions of subgroup vectors without a symbol and put
\[
      \mathcal E(T,\beta)=\{f\in\mathcal K^k:
                         \beta f\in T\ell^2(\Gamma)^n\}.
\]
This test is made **before** applying \(\alpha\).

The possible projections onto \(\overline{\mathcal E(T,\beta)}\) are exactly
\[
      \boxed{\quad P_C,\qquad C\in M_{j,k}(D),\qquad
          YP_C=ZP_C\quad\text{for some }Z\in M_{l,k}(D).\quad}      \tag{2}
\]
One may always take \(j=k\).
Equivalently the factorizations to use in (2) are
\[
                       Y=Z+Q C,\qquad Q\in M_{l,j}(R).
\]
For a given realization let \(r\) be the dimension of the closure of the whole subgroup domain of \(T^{-1}\), without the restriction to \(\beta\).
Then \(r\) is an integer and the loss of input dimension satisfies
\[
        k-\mathrm t(\pi_{\overline{\mathcal E(T,\beta)}})
              =\operatorname{rk} C\le n-r .                          \tag{3}
\]
In fact the inequality holds with rank in **every** normalized Sylvester matrix rank on \(R\).
For this assertion use a real-valued matrix rank with scalar identity of rank one, the product bound and additivity on direct sums, evaluating the input loss as the rank of the complementary projection.
The necessity in (2) and (3) work on any free extension in (1), even for an output initially known only to be in \(M_{l,k}(U_G)\), with the factorization over \(R\) asserted for \(Y\) over \(R\).

### The least loss

Write \(d(Y)\) for the infimum of the input loss over all realizations (1) in the fixed extension above.
Then
\[
 \inf_{Z\in M_{l,k}(D)}\operatorname{rk}(Y-Z)
      \le d(Y)=\inf\{\operatorname{rk} C:Y=Z+Q C\text{ as in (2)}\}.
\]
We have the following conclusions.

1. \(Y\) is over \(D\) exactly when loss zero is **attained**.
   In particular for the unrestricted finite-rank equation of [C131 v1](Yin_C_A0131_v1.md#statement), complete deletion is equivalent to attainment of zero for every scalar solution.
   For sufficiency it is enough to have density on the inputs in (1), without density on the unused right sides.
2. With the closures taken in rank distance in \(U_G\),
   \[
        \overline D^{\,\mathrm{rk}}=\overline R^{\,\mathrm{rk}}
            \quad\Longleftrightarrow\quad
           d(Y)=0\text{ for every finite matrix over }R
            \quad\Longleftrightarrow\quad
           d(y)=0\text{ for every }y\in R.                          \tag{4}
   \]
   No finite denominator or bounded nilpotence index is assumed.
3. For any \(b\in D\), put \(p=bb^\dagger\), and for \(k\ge1\) set \(Y=b^\dagger I_k\).
   Every (1) gives a \(Z\in M_k(D)\) for which
   \[
      \operatorname{rk}\big(b I_k-(b I_k)Z(b I_k)\big)
                   \le \operatorname{rk} C .
   \]
   If \(b\) belongs to the Jacobson radical \(\operatorname{Jac}(D)\), then
   \[
                   \boxed{\quad d(b^\dagger I_k)
                             = k\operatorname{rk} b .\quad}        \tag{5}
   \]
   The minimum is attained.
   The same minimum formula holds for each rank in (3), simultaneously for the same minimizing realization.
   For every realizing input projection in (2) one has \(\operatorname{rk} C\ge k\operatorname{rk} b\) in all those ranks, so \(n-r\ge\lceil k\operatorname{rk} b\rceil\).
   When \(p\) is central, the input projection is supported on \((1-p)I_k\).

For example, if the complex ranks have a finite common denominator on \(G\) but complete deletion fails there, [C775](Yin_C_A0775_v1.md#statement) gives a nonzero \(b\) of the last kind with central support equal to \(p\).
For this scalar output every \(k\)-fold realization loses **at least \(k\)** on the whole subgroup domain, and loses the entire input on that central summand.
Indeed the rank normalized on that summand gives \(b\) rank one.
There is no assertion that such a torsion-free group exists.

## Argument

### Recovering a rational matrix on the surviving inputs

The matrix operations below use the [regularity and graph description in C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).
In particular all relative inverses of rectangular matrices over \(R\) belong to \(R\).
Square matrices over \(D\) which are affiliated units have inverses over \(D\), by [Gram elimination](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations).
The positive pivots argument there also works with affiliated entries, since a Gram matrix of columns independent over \(U_G\) is a unit by positivity and finiteness.
The division closure is closed under adjoints by induction on rational expressions.

Apply [C1703 (1)](Yin_C_A1703_v1.md#statement) to (1).
There are a matrix \(M=A X+Y_0\in M_{n,r}(\mathbb CG)\) with independent affiliated columns and a right \(G\)-equivariant isometry \(V\) from \(\mathcal K^r\) into \(\ell^2(\Gamma)^n\) with
\[
 \mathcal K^n\cap T\ell^2(\Gamma)^n=M\mathcal K^r,\qquad
              TV=M,\qquad \pi_{\mathcal K^n}V=X
\]
on the subgroup inputs, for constant \(X,Y_0\).
Here \(M^\dagger=(M^*M)^{-1}M^*\) has entries in \(D\).
Use the zero maps when \(r=0\).
Put
\[
     P=I_n-MM^\dagger,\quad C=P\beta,\quad E=P_C,\qquad
                 Z=\alpha X M^\dagger\beta .                         \tag{6}
\]
Thus \(P\) is over \(D\), \(E\) over \(R\) and \(Z\) over \(D\).

If \(\beta f\) belongs to the actual range, it lies in \(M\mathcal K^r\) and \(C f=0\).
Conversely let \(v=M^\dagger\beta E\).
The projections
\[
              E_i=E\mathbf1_{[0,i]}(|v|)
\]
increase strongly to \(E\), since \(v=vE\) gives commutation with \(E\).
On \(E_i\mathcal K^k\) we have \(\beta E_i=M v E_i\) with \(vE_i\) bounded in the subgroup algebra.
This proves \(\overline{\mathcal E(T,\beta)}=E\mathcal K^k\), without interchanging an arbitrary intersection with closure.
The complementary projection and \(C\) have the same rank for any rank in (3) by factoring one through the other via \(C^\dagger\).
The same applies to \(MM^\dagger\) and \(I_r\).
Since complementary projections have ranks adding to the full size, \(P\) has rank \(n-r\), proving (3).
For the addition assertion the block diagonal of two complementary projections factors through the identity by their row and column, whose reverse product is the identity.

Represent the isometry at the identity vectors by a matrix \(V_0\) of square-integrable affiliated operators over \(\Gamma\).
Then \(TV_0=M\) and the entrywise conditional expectation onto the subgroup gives \(X\) on \(V_0\), by the two Hilbert space identities.
For each \(i\), in affiliated matrices
\[
            Y E_i=\alpha T^{-1}M v E_i=\alpha V_0 v E_i .
\]
This product is square-integrable, and its membership in the subgroup affiliated algebra places it in the subgroup square-integrable space by preservation of the spectral law.
Taking the subgroup expectation now gives \(\alpha X v E_i=Z E_i\).
Here bimodularity with the bounded right factor follows on square-integrable elements by approximation, as in [C1705 (5)](Yin_C_A1705_v1.md#recovering-the-expression-over-the-factor).
Thus \((Y-Z)E=0\) since its right support is orthogonal to every \(E_i\).
This gives necessity and the lower bound on \(d(Y)\) by the product bound.

Replacing \(C\) by \(C^*C\) preserves the kernel, giving the square choice in (2).
For \(Y\) over \(R\), agreement on \(E\) means \(Y-Z=(Y-Z)C^\dagger C\), giving the stated factorization.
Conversely each such factorization gives agreement.

### Realizing exactly the prescribed closure

Fix \(Y=Z+Q C\) as in (2).
Over \(\mathbb CG\) write
\[
           C=L_C T_C^{-1} B_C,\qquad Z=L_Z T_Z^{-1} B_Z
\]
with constant outside matrices and injective square pencils as above.
Use the same form \(Q=L_Q T_Q^{-1} B_Q\) over the two free factors by C1698.
Take the simultaneous equations on input \(f\)
\[
 \begin{aligned}
           T_C u&=B_C f, &\qquad T_Z v&=B_Z f,\\
          T_Q w&=B_Q L_C u, & (1-h)y&=L_C u .
 \end{aligned}
\]
The last equation acts in \(j\) coordinates.
Take the output \(L_Z v+L_Q w\).
The full pencil is block triangular with affiliated unit diagonal blocks, since \(h\) has infinite order.
The right input is a constant matrix times \(f\), and the output in the affiliated algebra is precisely \(Y f\).

On actual subgroup inputs for which the equations have Hilbert space solutions, \(u,v\) must lie in the subgroup spaces, since these two pencils have subgroup coefficients and are injective on the other right cosets.
But \((1-h)\ell^2(\Gamma)\cap\mathcal K=0\).
Indeed each left orbit of \(h\) meets \(G\) at most once by free product normal form.
A square-summable sequence on that orbit with first difference supported at one position is constant on each of the two tails and hence zero.
Thus \(L_C u=0\), and the affiliated evaluation of \(C\) kills \(f\) since it contains the actual product on such inputs.

Conversely, on the range of \(E=P_C\) cut the stack
\[
                       \binom{T_C^{-1}B_C}{T_Z^{-1}B_Z}E
\]
by the spectral projections of its modulus through \(i\), intersected with \(E\), just as after (6).
The resulting projections increase to \(E\), and on each one the first two equations have bounded solution operators with \(L_C u=0\).
Use \(w=y=0\) in the last equations.
This realizes exactly \(E\) after closure and proves sufficiency in (2).
In particular for \(Y\) over \(D\) the choice \(C=0,\ Z=Y\) realizes loss zero.
Conversely loss zero gives \(E=I\) by faithfulness, hence \(Y=Z\).
This proves the first conclusion by [C131 v1](Yin_C_A0131_v1.md#which-rationality-is-detected).

### Approximation with small loss of actual input dimension

If \(d(y)=0\) for every \(y\in R\), the lower bound on \(d\) puts \(R\) in the rank closure of \(D\).
This gives equality in (4), since \(D\subset R\).

Suppose conversely that the rank closures agree.
A small rank for \(Y-Z\) alone need not exhibit a rational matrix \(C\) in (2).
To get such a matrix use the [finite graph presentation](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) as in [C1698](Yin_C_A1698_v1.md#one-presentation-for-all-entries).
There are matrices \(L,M_0\) over \(\mathbb CG\) such that \(L z=M_0 y\) is solvable for every affiliated input \(y\), and a constant selector \(A_0\) reads \(Y y\) on every solution.
Thus
\[
                        Y=A_0 L^\dagger M_0 .
\]
Indeed \(L L^\dagger M_0=M_0\) by solvability.
Put \(S=LL^*\) and \(p=S S^\dagger\).
For a matrix \(v\) over \(D\) of the size of \(S\) put
\[
  Z_0=L^* S v S,\qquad
  C_0=S-S^3 v S,\qquad
     L^\dagger-Z_0=L^*(S^\dagger)^2 C_0 .                           \tag{7}
\]
The last formula uses \(L^\dagger=L^*S^\dagger\) and \((S^\dagger)^2 S^3=S\).
Since \(C_0p=C_0\), right multiplication by \(S^2\) preserves the rank of \(C_0\), with inverse operation multiplication by \((S^\dagger)^2\).
Consequently
\[
     \operatorname{rk} C_0
        =\operatorname{rk}(S^3-S^3 v S^3)
        \le\operatorname{rk}\big((S^3)^\dagger-v\big).
\]
Choose \(v\) approximating \((S^3)^\dagger\) in rank as closely as desired, possible by the hypothesis and [entrywise rank approximation](Yin_C_A0417_v1.md#operations-and-limits).
Equation (7) gives the desired factorization with \(Z=A_0 Z_0 M_0\) and \(C=C_0 M_0\), both over \(D\).
This proves (4).

### The radical

For arbitrary \(b\in D\) write \(B_0=b I_k\).
From (2),
\[
                  B_0-B_0 Z B_0=B_0(Y-Z)B_0=B_0 Q C B_0 .
\]
If \(b\in\operatorname{Jac}(D)\), \(I-B_0 Z\) is invertible over \(D\).
For a direct proof all entries of \(B_0 Z\) belong to the two-sided radical.
Pivot successively on the diagonal, where one minus any radical element is a unit.
The smaller Schur complement again has this form since the correction has entries in that ideal.
This proves the assertion, using the [radical unit test](Yin_C_A0788_v1.md#detecting-units-and-the-radical).
Hence \(B_0-B_0 Z B_0\) has the rank of \(B_0\) in every rank of (3).
For the opposite bound use \(C=B_0^*,\ Z=0\), since \(B_0^\dagger\) kills the kernel of \(B_0^*\).
The ranks of \(B_0^*\) and \(B_0\) agree even without assuming adjoint invariance of the abstract rank.
Indeed \(B_0 B_0^\dagger\) factors through \(B_0\) and \(B_0\) through that projection, which is also the right support of \(B_0^*\).
This proves (5) with simultaneous attainment.

Finally, on \(E=P_C\) we have
\[
                   (I-B_0 Z)E=(I-p I_k)E.
\]
If \(p\) is central, multiplying by \(p I_k\) and commuting it with the unit gives \(p I_k E=0\).
For the finite denominator application the radical element in [C775 (1)](Yin_C_A0775_v1.md#statement) is positive with both supports equal to a nonzero central projection if \(D\ne R\).
Thus the normalized rank on that cut gives the lower bound \(k\) in (3).
This argument gives no such conclusion solely from \(D\ne R\) at infinite denominator, where a zero radical need not imply regularity for general discrete groups by [C788 (4)](Yin_C_A0788_v1.md#statement).

## Current assessment

[Selected decision](#decision-reviewed-input-closures)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:27 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Characterization of the closed input domains, density, approximation in rank, sharp repeated losses in the radical and consequences at finite denominator. |
| argument | [Argument](#argument) | Rectangular rational recovery on the restricted right sides, realization by an added difference, factorization through a small rational matrix using (7), the radical unit and all rank comparisons. |
| dependency | [C1698](Yin_C_A1698_v1.md#decision-reviewed-single-inverse) | The free extension over which all matrices in the original regular closure are rational and their finite graph presentations before adjoining extra coordinates. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Ordinary pencils for rational operations and the Gram argument for inverting matrices. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Regular matrix operations and the finite systems presenting all scalar regular expressions. |
| dependency | [C1703](Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | The actual range M and its isometric lift on the subgroup, with r independent columns. |
| dependency | [C1705](Yin_C_A1705_v1.md#decision-reviewed-factor-expectation) | Conditional expectation through bounded right spectral cuts in the proof of (5). |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with the unrestricted finite-rank equation for the complete deletion interpretation. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Entrywise approximation for matrices and the rank metric. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | The radical unit test with its elementary justification and the scope limitation at unbounded denominator. |
| dependency | [C775](Yin_C_A0775_v1.md#decision-reviewed-radical) | The full central radical support and its nonvanishing at finite denominator in case of failure. |

### Decision reviewed-input-closures

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:32 |
| status | proved |
| reason | I accept the proof. Only the actual right sides need to be tested for density. The small rational matrix in (7) gives the approximation assertion without claiming attainment. All conclusions of part 3 starting at (5), including the central support restriction, assume membership of b in the Jacobson radical. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Characterization of the closed input domains, density, approximation in rank, sharp repeated losses in the radical and consequences at finite denominator. |
| argument | [Argument](#argument) | Rectangular rational recovery on the restricted right sides, realization by an added difference, factorization through a small rational matrix using (7), the radical unit and all rank comparisons. |
| dependency | [C1698](Yin_C_A1698_v1.md#decision-reviewed-single-inverse) | The free extension over which all matrices in the original regular closure are rational and their finite graph presentations before adjoining extra coordinates. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Ordinary pencils for rational operations and the Gram argument for inverting matrices. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Regular matrix operations and the finite systems presenting all scalar regular expressions. |
| dependency | [C1703](Yin_C_A1703_v1.md#decision-reviewed-factor-domain) | The actual range M and its isometric lift on the subgroup, with r independent columns. |
| dependency | [C1705](Yin_C_A1705_v1.md#decision-reviewed-factor-expectation) | Conditional expectation through bounded right spectral cuts in the proof of (5). |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence with the unrestricted finite-rank equation for the complete deletion interpretation. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Entrywise approximation for matrices and the rank metric. |
| dependency | [C788](Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | The radical unit test with its elementary justification and the scope limitation at unbounded denominator. |
| dependency | [C775](Yin_C_A0775_v1.md#decision-reviewed-radical) | The full central radical support and its nonvanishing at finite denominator in case of failure. |
| review | [R1920](../audits/reviews/Yin_R_A1920_v1.md#finding) | Independent review of the domain classification, all rank comparisons, the two distinct density criteria, and the radical bounds with the finite denominator application. |
