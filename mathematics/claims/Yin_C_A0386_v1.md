---
author: Yin
---

# Characteristic-polynomial heights and finite cyclic matching bounds

## Statement

For \(A\in GL_d(\mathbb F_q(s))\), q a prime power and \(d\ge1\), write
\[
        \det(TI-A)=T^d+c_1T^{d-1}+\cdots+c_d.
\]
Define h(A) as the maximum degree of the relatively prime polynomial coordinates representing \([1,c_1,\ldots,c_d]\) after clearing denominators and dividing their common gcd.
Then, for every integer n,
\[
                 h(A^n)=|n|h(A),\qquad
                 h(A)=0\ \Longleftrightarrow\ A\text{ has finite order}.       \tag{H}
\]
In particular the formula includes negative, zero and Frobenius powers.

Let \(\Gamma\), \(\rho:\Gamma\hookrightarrow\mathcal D^\times/K^\times\), \(K=\mathbb F_2(s)\), and \(\dim_K\mathcal D=9\) be the actual Gardam model of [C108](Yin_C_A0108_v1.md#statement).
Use the full nine-dimensional adjoint representation \(\mathcal A(g)=\operatorname{Ad}(\rho(g))\), and put \(H(g)=h(\mathcal A(g))\).
For every nonidentity g this is a positive, conjugacy-invariant, exactly computable integer.
If \(g,w\ne1\) and w is conjugate in \(\Gamma\) to \(g^n\), then
\[
                           |n|=H(w)/H(g).                    \tag{M}
\]
For any supplied finite \(W\subseteq\Gamma\setminus\langle g\rangle\), define
\[
\begin{split}
 J(W,g)&=\{n\in\mathbb Z:\exists w\in W,\ w\sim g^n\},\\
 B(W,g)&=\bigcup_{\substack{w\in W\\H(g)\mid H(w)}}
                      \{-H(w)/H(g),H(w)/H(g)\}.
\end{split}
\]
Then B is an exactly computable finite set satisfying
\[
                     J(W,g)\subseteq B(W,g),\qquad |B(W,g)|\le2|W|.
                                                               \tag{B}
\]
If an arbitrary finite complex Laurent polynomial P and coefficients \(b_w\in\mathbb C\) give a nilpotent
\[
                         D=P(g)+\sum_{w\in W}b_w w,
\]
then \(P_0=0\) and \(\operatorname{supp}P\subseteq B(W,g)\).
For nonempty W, every exponent in that support has absolute value at most
\(\lfloor\max_{w\in W}H(w)/H(g)\rfloor\); for empty W one has P=0.
These are necessary conditions for nilpotence, with no restriction on the nilpotence index.

The actual adjoint characteristic polynomial is invariant under inversion.
Consequently comparing the full characteristic polynomial with those of the two remaining powers can exclude both signs but cannot distinguish them.
For the specific actual words, with uppercase letters denoting inverses,
\[
 H(c)=2,\quad H(bca)=6,\quad H(cc)=4,\quad H(acA)=2,
 \qquad \chi_{bca}=\chi_{ccc},
\]
where \(\chi_w(T)=\det(TI-\mathcal A(w))\).
Nevertheless bca is conjugate to neither \(c^3\) nor \(c^{-3}\), while acA is conjugate to c and is outside \(\langle c\rangle\).
Thus
\[
                 J(\{bca\},c)=\varnothing,
                 \qquad J(\{acA\},c)=\{1\}.
\]
The proof retains all ten exact coefficients of these micro-examples and their native verification.
No claim that B equals J, that matching spectra imply actual group conjugacy, or that these conditions establish a group-algebra domain theorem is made.

## Argument

### Height and the local formula

Let \(K=\mathbb F_q(s)\), where q is a prime power, and let \(A\in GL_d(K)\) have characteristic polynomial \(T^d+c_1T^{d-1}+\cdots+c_d\).
Clear denominators from \([1,c_1,\ldots,c_d]\) and divide the polynomial coordinates by their common gcd.
Define h(A) as the maximum degree of the resulting relatively prime polynomial coordinates; this is independent of their common scalar choice.

For a monic irreducible P use \(v_P(P)=1\), with weight \(\deg P\), and use \(v_\infty(f/g)=\deg g-\deg f\), with weight one.
Factoring a rational function gives the product formula \(\sum_v\deg(v)v(b)=0\) for \(b\in K^\times\).
Thus
\[
 h(A)=-\sum_v\deg(v)\min\{0,v(c_1),\ldots,v(c_d)\}.       \tag{1}
\]
Indeed a relatively prime polynomial coordinate vector has minimum valuation zero at every finite place and minimum valuation minus its maximum degree at infinity.
Scaling the vector changes this sum by the zero product-formula sum.
Use \(v(0)=+\infty\).

### Exact power formula

The accepted external valuation input is the following precise interface: a discrete valuation v on a field K extends to a rational-valued valuation on every finite algebraic extension L/K, with restriction exactly v on K.
The [Stacks source inspection](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) derives it from official Tags 00IA and 0ASH, in their online statements and displayed proofs read on 2 December 2026.
The first supplies a valuation ring inside L dominating the base valuation ring; the second makes the extension value group a finite-index overgroup of the base integer value group.
Its order-preserving rational normalization gives the asserted restriction.
The source's Zorn and lying-over foundations are accepted at their usual statement scope, not independently re-audited here.
Only existence and normalization are used: neither uniqueness, separability, unramifiedness nor equality in a ramification-degree formula is required.
For the present application, K is the specified rational function field, v is one of its discrete places, and L is a finite splitting field of one characteristic polynomial, which may be inseparable.

Extend v to such a splitting field and list the nonzero eigenvalues \(\lambda_1,\ldots,\lambda_d\) with multiplicity.
For a polynomial F put \(m(F)=\min_i v(F_i)\).
Then \(m(FG)=m(F)+m(G)\): choose the smallest indices attaining the two minima.
At their sum index exactly their product has the minimum possible valuation; any other term has an index below one of these first minimum indices and therefore strictly larger valuation.
There is consequently no cancellation of the minimum.
Factoring the characteristic polynomial into its linear factors gives
\[
 \min\{0,v(c_1),\ldots,v(c_d)\}
                =\sum_i\min\{0,v(\lambda_i)\}.             \tag{2}
\]
The extension is normalized to restrict exactly to v on K, rather than to have integer value group on the splitting field; no extra ramification factor is inserted in (2).
Triangularization over a splitting field shows that the eigenvalues of \(A^n\) are \(\lambda_i^n\), counted with multiplicity, for every positive integer n, including powers divisible by the characteristic.
Equations (1) and (2) give \(h(A^n)=n h(A)\).

The characteristic coefficient vector for \(A^{-1}\) is projectively equal to \([c_d,c_{d-1},\ldots,c_1,1]\), because \(c_d\ne0\).
Reversing coordinates preserves the height, hence \(h(A^{-1})=h(A)\).
As \(A^0=I\) has constant characteristic coefficients, this proves
\[
                         h(A^n)=|n|h(A)\qquad(n\in\mathbb Z).       \tag{3}
\]
There is no error term or exception for Frobenius powers.

### Height zero and the finite constant field

If h(A)=0, every primitive polynomial coordinate is constant.
The first original coordinate is one, so all characteristic coefficients belong to \(\mathbb F_q\).
All eigenvalues belong to a finite extension of this finite field and have finite multiplicative order.
A common power of A is unipotent, and a sufficiently high power of the characteristic makes it the identity.
Thus A has finite order.
Conversely finite order and (3) force h(A)=0.
The finite constant field is essential; the height-zero implication is not claimed over an arbitrary infinite constant field.

### Actual finite exponent candidates

Put \(H(g)=h(\operatorname{Ad}(\rho(g)))\) for the actual projective model of C108.
By accepted C383 the adjoint representation is faithful and \(\Gamma\) is torsion-free, so \(H(g)\) is a positive integer whenever \(g\ne1\).
It is invariant under group conjugacy, because the characteristic polynomial is.
For \(w\sim g^n\), with \(g,w\ne1\), equation (3) gives
\[
                         |n|=H(w)/H(g).                       \tag{4}
\]
If the quotient is not a positive integer, w matches no power of g.
If it is the integer N, only the exponents \(N,-N\) remain, and C383 says that w can match at most one of them.
Exact characteristic-polynomial comparison with \(g^N,g^{-N}\) can eliminate candidates; equality is only necessary for actual group conjugacy.
For this adjoint representation the characteristic polynomial is unchanged by taking inverses.
Indeed the [nondegenerate reduced-trace pairing](../claims/Yin_C_A0110_v5.md#the-actual-rank-and-common-kernel-inputs) on the full central simple algebra is invariant under conjugation, so the inverse adjoint matrix is conjugate to its transpose by the pairing matrix.
Equivalently, after splitting the degree-three algebra the eigenvalues are all nine ratios \(\lambda_i/\lambda_j\), whose multiset is closed under inversion.
Thus characteristic-polynomial filtering cannot distinguish the two signs: it either excludes both or leaves both as necessary candidates.
For any supplied finite \(W\subseteq\Gamma\setminus\langle g\rangle\), as in C383, this procedure computes a finite superset of \(J(W,g)\), not necessarily J itself.
Consequently the nilpotent condition in C383 forces the Laurent polynomial to be supported inside this explicitly computable finite exponent set.
More precisely, define
\[
 B(W,g)=\bigcup_{\substack{w\in W\\H(g)\mid H(w)}}
                  \{-H(w)/H(g),H(w)/H(g)\}.
\]
Then \(J(W,g)\subseteq B(W,g)\), \(|B(W,g)|\le2|W|\), and every nilpotent \(P(g)+\sum_{w\in W}b_w w\) has \(P_0=0\) and \(\operatorname{supp}P\subseteq B(W,g)\).
In particular its absolute Laurent degree is at most \(\lfloor\max_{w\in W}H(w)/H(g)\rfloor\), with the empty-W case giving P=0.
No annihilator or all-support domain assertion follows.

### Computability from actual finite words

Use the K-basis \(\theta^iX^j\), \(0\le i,j<3\), with \(\theta^3=\theta+1\), \(X\theta=\theta^2X\), and \(X^3=s\).
Multiply the given word's factors \(X+c_p\) and their inverses exactly over this basis to obtain its representative f.
Conjugating all nine basis elements by f gives a matrix over K, independent of central rescaling of f.
Finite rational-function arithmetic, a characteristic determinant and univariate polynomial gcd/lcm operations then compute h exactly.
No finite quotient, truncation or uniform bound on word length is needed for termination on each supplied finite word.
This is mathematical computability, not a uniform complexity guarantee.

### Small examples

The proof is independent of finite diagnostics.
The [retained standard-library probe](../computations/programs/Yin_J_A0005/characteristic_height_probe.py) and its [reproduction scope](../computations/programs/Yin_J_A0005/readme.md#characteristic-polynomial-height-diagnostic) retain an exact calculation for c, bca, cc and acA, together with inverse c and the one height-forced candidate ccc.
Here an uppercase letter is its actual group inverse.
The output contains the full nine-dimensional rational adjoint matrices, all ten characteristic coefficients and the primitive projective coordinates.
No word set was enumerated.

Write \(S=s+1\) and
\[
 \chi_w(T)=T^9+u_1T^8+u_2T^7+u_3T^6+u_4T^5
                  +u_4T^4+u_3T^3+u_2T^2+u_1T+1.
\]
The coefficients computed exactly are

| Actual words | \(u_1\) | \(u_2\) | \(u_3\) | \(u_4\) | H |
| --- | --- | --- | --- | --- | --- |
| c, acA, C | \(1/S\) | \(s/S^2\) | \(s/S\) | \(s/S^2\) | 2 |
| cc | \(1/S^2\) | \(s^2/S^4\) | \(s^2/S^2\) | \(s^2/S^4\) | 4 |
| bca, ccc | \((s^2+s+1)/S^2\) | \((s^5+s^4+s^3+s^2+s)/S^6\) | \((s^5+s^3+s)/S^6\) | \((s^3+s^2+s)/S^4\) | 6 |

The actual control \(acA=aca^{-1}\) is conjugate to c, while c and C cannot be conjugate by C383, although they have the same polynomial.
For w=bca and g=c the height ratio forces \(n\in\{-3,3\}\).
Both candidates pass the entire characteristic-polynomial test by the table and inverse symmetry.
Nevertheless neither is conjugate to bca.
Indeed the seven-letter assignment
\[
           \epsilon(a,b,c,d,e,f,g)=(0,1,1,1,1,0,0)\in C_2^7
\]
sums to zero on each of the actual relators acb, add, afg, bbf, cef, cdg and eeg, so defines a group homomorphism \(\epsilon:\Gamma\to C_2\).
It takes bca to zero and \(c^{\pm3}\) to one.
This excludes conjugacy of bca with every power of c, and in particular proves \(bca\notin\langle c\rangle\).
Thus the transverse-set hypothesis is satisfied and \(J(\{bca\},c)=\varnothing\).

For the other control, we must also verify \(acA\notin\langle c\rangle\).
If \(acA=c^n\), its conjugacy with c and C383's power separation force n=1.
Suppose then that \(aca^{-1}=c\).
In the faithful projective model, put \(L_a=X+\theta^4\) and \(L_c=X+1\), using \(c_a=\theta^{3\psi(a)}=\theta^{18}=\theta^4\) from C108.
Projective commutation would give \(L_aL_c=\alpha L_cL_a\) for \(\alpha\in K^\times\).
In the unique \(E(s)\)-coordinate expansion on \(1,X,X^2\), both products have X-squared coefficient one, so \(\alpha=1\).
But the difference of their X coefficients is \(\theta^4+\theta^8=\theta^4+\theta=\theta^2\ne0\).
They do not commute, a contradiction.
Therefore \(acA\notin\langle c\rangle\), and its actual conjugacy with c together with power separation gives \(J(\{acA\},c)=\{1\}\).
This gives an actual isospectral obstruction to treating the height-plus-characteristic-polynomial test as a complete group-conjugacy criterion.
The group-character check closes this particular finite matching instance; no general sufficiency of all character and spectral tests is asserted.


## Scope and evidence

The all-integer height proof and finite candidate deduction are mathematical arguments, independent of the finite diagnostic.
The only accepted external source interface is the discrete-valuation extension and normalization described above; the local Gauss minimum formula and global height calculation are proved here.
The actual-group inputs are the accepted C383 torsion, faithful-adjoint and nilpotent class-matching conclusions, the C108 basis and actual letter model, and the full reduced-trace pairing used in C110 v5.
The finite table is supported by the exact retained J5 program, its explicit fixed words and all recorded rational coefficients, with no word-ball or truncation premise.
Its development checks alone do not constitute independent review; the complete proof, source interfaces and exact native-supported examples were independently checked in [R321](../audits/reviews/Yin_R_A0321_v1.md#whole-height-finding).

The computable set B bounds all possible cyclic exponents for each supplied finite W.
It does not settle conjugacy of the remaining candidates, class-balanced nilpotence, arbitrary finite support in the fixed group, or the all-torsion-free-group contract of A0002.
The finite field of constants is essential to the height-zero finite-order conclusion.
No efficiency guarantee uniform over input word length or candidate exponent size is asserted.

## Assessment history

### Decision height-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T11:56 |
| status | open |
| reason | The complete height argument, exact actual-group interfaces, finite exponent consequence and full micro-example evidence are fixed for independent whole-chain review; no such review is yet selected. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact all-integer height formula, finite-order characterization over finite constants, positive actual-group height, computable matching superset and nilpotent exponent bound, inverse spectral symmetry and both actual matching controls. |
| argument | [Argument](#argument) | Local Gauss minima and global projective height, all-sign powers, actual-word computation, exact finite table, parity exclusion and projective noncommutation establishing the legitimate transverse control. |
| dependency | [Accepted class matching](Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) | Actual Gardam torsion-freeness, faithful full adjoint representation, distinct integer-power conjugacy classes, and nilpotent cyclic coefficients supported on the actual matching set. |
| dependency | [Accepted skew model](Yin_C_A0108_v1.md#decision-skew-triangle-model) | The actual projective word model, center and nine-dimensional basis, the finite field and its multiplication, and the precise letter parameters used for exact computation and noncommutation. |
| dependency | [Full trace-pairing input](Yin_C_A0110_v5.md#decision-reviewed-short-chains) | Only nondegeneracy of the full reduced-trace pairing proved in the actual-rank section; no original cubic condition, chain test or common-kernel conclusion is used here. |
| dependency | [Valuation-extension source interface](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Only official Tags 00IA and 0ASH, read online on 2 December 2026 and recorded in finite-extension-valuation, giving existence and rational normalization for a valuation on a finite algebraic splitting field, including inseparable cases. |
| dependency | [Exact finite native](../computations/programs/Yin_J_A0005/characteristic_height_probe.py) | The specified c, bca, cc, acA, inverse-c and height-forced ccc computations, exact full adjoint matrices and characteristic coefficients, primitive coordinates, heights and parity controls; no support for the all-integer theorem is inferred from sampling. |
| dependency | [Native reproduction and scope](../computations/programs/Yin_J_A0005/readme.md#characteristic-polynomial-height-diagnostic) | Exact basis, polynomial encoding, required frozen helper programs, standard-library runtime, fixed finite inputs and complete replaceable output generation. |

### Decision reviewed-height-bounds

| Field | Value |
| --- | --- |
| date | 2026-12-02T12:17 |
| status | proved |
| reason | Independent whole-chain review verifies the exact height law, actual finite exponent bounds, all source and group-model interfaces, and the complete fixed characteristic-polynomial examples, without a general conjugacy or domain conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact all-integer height formula, finite-order characterization over finite constants, positive actual-group height, computable matching superset and nilpotent exponent bound, inverse spectral symmetry and both actual matching controls. |
| argument | [Argument](#argument) | Local Gauss minima and global projective height, all-sign powers, actual-word computation, exact finite table, parity exclusion and projective noncommutation establishing the legitimate transverse control. |
| dependency | [Accepted class matching](Yin_C_A0383_v1.md#decision-reviewed-class-trace-matching) | Actual Gardam torsion-freeness, faithful full adjoint representation, distinct integer-power conjugacy classes, and nilpotent cyclic coefficients supported on the actual matching set. |
| dependency | [Accepted skew model](Yin_C_A0108_v1.md#decision-skew-triangle-model) | The actual projective word model, center and nine-dimensional basis, the finite field and its multiplication, and the precise letter parameters used for exact computation and noncommutation. |
| dependency | [Full trace-pairing input](Yin_C_A0110_v5.md#decision-reviewed-short-chains) | Only nondegeneracy of the full reduced-trace pairing proved in the actual-rank section; no original cubic condition, chain test or common-kernel conclusion is used here. |
| dependency | [Valuation-extension source interface](../audits/literature/The26b/Yin_U001.md#the26b-u001) | Only official Tags 00IA and 0ASH, read online on 2 December 2026 and recorded in finite-extension-valuation, giving existence and rational normalization for a valuation on a finite algebraic splitting field, including inseparable cases. |
| dependency | [Exact finite native](../computations/programs/Yin_J_A0005/characteristic_height_probe.py) | The specified c, bca, cc, acA, inverse-c and height-forced ccc computations, exact full adjoint matrices and characteristic coefficients, primitive coordinates, heights and parity controls; no support for the all-integer theorem is inferred from sampling. |
| dependency | [Native reproduction and scope](../computations/programs/Yin_J_A0005/readme.md#characteristic-polynomial-height-diagnostic) | Exact basis, polynomial encoding, required frozen helper programs, standard-library runtime, fixed finite inputs and complete replaceable output generation. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0321_v1.md#whole-height-finding) | Entire statement and proof, precise accepted inputs, all exact coefficients and legitimate transverse examples, with finite computations kept separate from the universal height argument. |

## Current assessment

[Selected decision](#decision-reviewed-height-bounds)
