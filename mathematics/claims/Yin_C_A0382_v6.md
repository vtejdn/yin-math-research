---
author: Yin
---

# Two arbitrary conjugate transvections give unbounded cyclic Schur descent

## Statement

Let \(V=\Gamma(3)\le SL_3(\mathbb Z)\), \(b=I+3E_{12}\), \(u=I+3E_{21}\), \(H=\langle b\rangle\), and \(T=\langle u\rangle\).
All group-ring coefficients are complex, and affiliated rings have their actual canonical subgroup embeddings.
For arbitrary \(w_1,w_2\in V\), put \(t_i=w_i^{-1}uw_i\) and \(A=\langle t_1,t_2\rangle\).
Then
\[
                       H\cap gAg^{-1}=\{1\}\qquad(g\in V).      \tag{1}
\]
Consequently
\[
 a,B,C\in\mathbb CV,\quad |\operatorname{supp}C|\le2,\quad
 r\in U(T),\quad a-BrC\in U(H)
       \quad\Longrightarrow\quad a-BrC\in\mathbb CH.             \tag{2}
\]
The same conclusion holds when \(|\operatorname{supp}B|\le2\), with arbitrary C.
The other outer coefficient and a have arbitrary finite support in V.
The element r may be unbounded, nonrational or a zero divisor in U(T), and neither outer coefficient is assumed to be a group-ring unit.
In particular r may be the actual unbounded inverse \((1-u)^{-1}\).
No assertion requires that the displayed support choices themselves produce a nonzero cyclic output.

This controls every two-label outer support for this cyclic coefficient algebra.
It does not cover three arbitrary outer support labels, noncyclic denominators, the unrestricted scaling-HNN intersection or the original canonical-rank Task.
The complete argument and the selected fixed inputs are independently checked in the selected assessment below.

## Inputs

The [opposite-root separation](Yin_C_A0382_v3.md#decision-reviewed-opposite-root-descent) is used only after a transvection subgroup element is shown to be conjugate to a power of u.
The [common-subgroup extraction](Yin_C_A0382_v4.md#a-common-subgroup-injection-and-finite-coefficient-extraction) supplies the actual affiliated coefficient implication once (1) is established.
The [projective-interval argument](Yin_C_A0382_v5.md#unipotent-elements-in-the-actual-free-subgroup) is used with the larger signed parameters explicitly checked below; the fixed v5 proof remains a direct argument input.
All primitive-vector, leading-valuation and three-dimensional rank calculations are supplied directly.

## Argument

### Exact vectors, rows and two scalar pairings

Write
\[
 v_i=w_i^{-1}e_2,\qquad \alpha_i=e_1^{\mathsf T}w_i,\qquad
 N_i=t_i-I=3v_i\alpha_i.
\]
The columns and rows are primitive integer vectors, because they are columns and rows of unimodular integer matrices.
They satisfy
\[
 \alpha_i v_i=0,\qquad v_i\equiv e_2\pmod3,
 \qquad \alpha_i\equiv e_1^{\mathsf T}\pmod3.
\]
Put \(\eta=\alpha_1v_2\), \(\theta=\alpha_2v_1\).
Both are integers divisible by three.
These scalar pairings give three exhaustive cases, after interchanging indices when necessary.

We will use the following leading-matrix observation.
For any nonidentity \(q\in V\), write \(q-I=3^kM\), where k is the minimum three-adic valuation of its nonzero entries and \(M\not\equiv0\pmod3\).
For every \(g\in V\), the leading reduction of \(gqg^{-1}-I\) is the same nonzero matrix \(M\bmod3\), since \(g,g^{-1}\equiv I\pmod3\).
If a conjugate equals \(b^\ell\), \(\ell\ne0\), this reduction must be a nonzero scalar multiple of \(E_{12}\).
In particular, its image must be \(\mathbb F_3e_1\) and its row space must be \(\mathbb F_3e_2^{\mathsf T}\).
The common integer power is divided out before reduction; no zero residue is cancelled.

### Both pairings vanish

Suppose \(\eta=\theta=0\).
Then \(N_1N_2=N_2N_1=0\), so all group elements have the form
\[
                             q=I+mN_1+nN_2\qquad(m,n\in\mathbb Z).
                                                               \tag{3}
\]
Negative powers are included because \(N_i^2=0\).
If \(v_1,v_2\) are dependent over \(\mathbb Q\), their primitive integral property makes them equal up to sign, and their congruences modulo three exclude the minus sign.
Thus they are the same primitive column, and every nonzero \(q-I\) has the form \(v_1\beta\) with an integer row \(\beta\).
After removal of its minimum power of three, its nonzero reduction has image \(\mathbb F_3e_2\), which is incompatible with a nonzero multiple of \(E_{12}\).

If \(v_1,v_2\) are independent, their span W has dimension two.
Both \(\alpha_1\) and \(\alpha_2\) vanish on W because all four pairings vanish.
The annihilator of W has dimension one, so the two primitive integer rows are equal up to sign, and again their reductions exclude the minus sign.
Every nonzero \(q-I\) is therefore \(v\alpha_1\) with an integer column v, and its leading reduction has row space \(\mathbb F_3e_1^{\mathsf T}\), again incompatible with \(E_{12}\).
The leading-matrix observation proves (1) in this case.

### Exactly one pairing vanishes

After interchanging the indices, suppose \(\eta=0\) and \(\theta\ne0\).
The two columns and the two rows are each independent over \(\mathbb Q\): dependence of either pair, together with the zero self-pairings, would also give \(\theta=0\).
One has
\[
 N_1N_2=0,\qquad N_2N_1=9\theta\,v_2\alpha_1=:Z,
\]
and every product involving three of the N_i is zero.
Also Z times either N_i, or either N_i times Z, is zero.
Since \((I+N_i)^{-1}=I-N_i\), expanding any word shows that every q in A has the form
\[
                       q-I=mN_1+nN_2+kZ,
                         \qquad m,n,k\in\mathbb Z.             \tag{4}
\]
Only this containment is needed; no assertion that every integer triple occurs is used.
Relative to the independent column pair \((v_1,v_2)\) and row pair \((\alpha_1,\alpha_2)\), the coefficient matrix of (4) is
\[
                        \begin{pmatrix}3m&0\\9k\theta&3n\end{pmatrix}.
\]
The column map is injective and the row map is surjective, so the rank of \(q-I\) over \(\mathbb Q\) equals the rank of this two-by-two matrix.
If q is conjugate to a nonzero power of b, that rank is one, forcing \(mn=0\).
When n=0, (4) has common row \(\alpha_1\); when m=0, it has common column \(v_2\).
For a nonzero matrix these respectively give leading row space \(\mathbb F_3e_1^{\mathsf T}\) or leading image \(\mathbb F_3e_2\), by the same primitive-vector and minimum-valuation argument as above.
Neither can be a nonzero multiple of \(E_{12}\).
This proves (1) in the one-zero case, including \(m=n=0\) with a nonzero commutator term.

### Both pairings are nonzero

Suppose \(\eta\theta\ne0\).
The columns are independent and their two-dimensional span W is invariant under both t_i.
In the ordered basis \((v_1,v_2)\) their restrictions are
\[
             X_\eta=\begin{pmatrix}1&3\eta\\0&1\end{pmatrix},
             Y_\theta=\begin{pmatrix}1&0\\3\theta&1\end{pmatrix}.
                                                               \tag{5}
\]
Since \(\eta,\theta\) are nonzero multiples of three, the nonzero parameters have absolute value at least nine.
The [projective-interval argument in the fixed two-root theorem](Yin_C_A0382_v5.md#unipotent-elements-in-the-actual-free-subgroup) applies with these parameters, for the following explicit reason.
For nonzero integers m,n, translation by \(3\eta m\) sends \([-1,1]\) compactly into the projective interval \(|z|>1\), and
\[
 \left|\frac{z}{3\theta nz+1}\right|
 \le\frac{|z|}{3|\theta n||z|-1}\le\frac18
                       \qquad(|z|\ge1).
\]
The inverse-pole location and the value at infinity satisfy the same strict interval inclusions.
Thus any cyclically reduced mixed product of nonzero powers of (5) has a projective fixed point in each of two disjoint interval interiors.
It is not projectively the identity because it maps one closed interval strictly into its interior.
Its two distinct real eigenlines consequently have distinct eigenvalues, and its determinant-one trace has absolute value greater than two.
This proves the required hyperbolic-word conclusion without an assumption about the signs of \(\eta\) or \(\theta\).

The same interval argument is the usual free-pair ping-pong proof, so the restrictions (5) freely generate.
Equivalently, a nontrivial reduced word is conjugate to a nonzero single-generator power or a cyclically reduced mixed word; the former is a nonidentity unipotent and the latter is hyperbolic by the preceding calculation.
Hence no nontrivial reduced word is the identity.
The actual generators t_1,t_2 therefore also form a free pair.
Every nonidentity unipotent q in A must be conjugate inside A to a nonzero power of t_1 or t_2, since a mixed cyclically reduced word has a nonunipotent restriction to W.
Such q is V-conjugate to a nonzero power of u.
The [accepted opposite-root separation](Yin_C_A0382_v3.md#decision-reviewed-opposite-root-descent) excludes every such conjugacy into H.
This proves (1) in the last case.

### Actual coefficient extraction and remaining boundary

The three cases establish (1) for every pair w_1,w_2.
If C has at most two support labels, write \(C=\sum_i\gamma_iw_i\); the zero and singleton cases cause no difficulty.
For the resulting A, actual conjugation gives \(w_i^{-1}rw_i\in U(A)\), and
\[
                    a-BrC=a-\sum_i\gamma_iBw_i(w_i^{-1}rw_i)
                                        \in\mathbb CV\,U(A).
\]
The fixed C382 v4 extraction implication now gives (2) when this element belongs to U(H).
Its cutoff is taken in the one common U(A); no Ore hypothesis or unbounded conditional expectation is inserted.
Taking adjoints gives the symmetric bound of two on the left outer support.
Neither outer coefficient is assumed invertible.

This controls the first arbitrary two-right-label instance of the cyclic unbounded inverse problem.
It is not a classification of subgroups generated by three or more conjugate transvections.
With more generators, a subgroup may contain transvections of a different leading root direction, and no conjugate-separation theorem is supplied here.
The actual cyclic descent for arbitrary finite outer support, a general group-ring denominator, and the original scaling-HNN rank question remain unresolved.

## Assessment history

### Decision two-transvection-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T14:20 |
| status | open |
| reason | The exhaustive pairing classification, separation under every vertex conjugator and arbitrary two-label affiliated descent await complete independent review, including the exact common-subgroup and interval inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every pair of conjugate transvections and ambient vertex conjugator, arbitrary affiliated cyclic r, and a bound of two on either outer support with the other finite support unrestricted. |
| argument | [Argument](#argument) | Exact integral columns and rows, three exhaustive pairing cases, leading root direction, rank-one nilpotent classification, signed hyperbolic-word argument and ordered coefficient extraction with the adjoint case. |
| dependency | [Opposite-root separation](Yin_C_A0382_v3.md#decision-reviewed-opposite-root-descent) | No nonzero powers of T are conjugate into H by vertex elements. |
| dependency | [Common-subgroup extraction](Yin_C_A0382_v4.md#a-common-subgroup-injection-and-finite-coefficient-extraction) | Complete finite algebraic injection and extraction under conjugate separation, with no Ore or boundedness hypothesis. |
| dependency | [Projective interval input](Yin_C_A0382_v5.md#unipotent-elements-in-the-actual-free-subgroup) | Two disjoint projective-interval fixed points and the exclusion of nonidentity unipotents for cyclically reduced mixed words, with the larger signed parameters checked in this version. |

### Decision reviewed-two-transvection-descent

| Field | Value |
| --- | --- |
| date | 2026-12-02T14:29 |
| status | proved |
| reason | Independent whole-proof review verifies the exhaustive two-transvection classification and unbounded cyclic descent for every two-label support on either outer side, with the other outer support arbitrary. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Every pair of conjugate transvections and ambient vertex conjugator, arbitrary affiliated cyclic r, and a bound of two on either outer support with the other finite support unrestricted. |
| argument | [Argument](#argument) | Exact integral columns and rows, three exhaustive pairing cases, leading root direction, rank-one nilpotent classification, signed hyperbolic-word argument and ordered coefficient extraction with the adjoint case. |
| dependency | [Opposite-root separation](Yin_C_A0382_v3.md#decision-reviewed-opposite-root-descent) | No nonzero powers of T are conjugate into H by vertex elements. |
| dependency | [Common-subgroup extraction](Yin_C_A0382_v4.md#a-common-subgroup-injection-and-finite-coefficient-extraction) | Complete finite algebraic injection and extraction under conjugate separation, with no Ore or boundedness hypothesis. |
| dependency | [Projective interval input](Yin_C_A0382_v5.md#unipotent-elements-in-the-actual-free-subgroup) | Two disjoint projective-interval fixed points and the exclusion of nonidentity unipotents for cyclically reduced mixed words, with the larger signed parameters checked in this version. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0328_v1.md#whole-two-transvection-finding) | Entire statement and argument, all direct dependencies and their new applications, every stated comparison and the exact remaining scope. |

## Current assessment

[Selected decision](#decision-reviewed-two-transvection-descent)
