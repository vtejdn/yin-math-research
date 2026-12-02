---
author: Yin
---

# Three conjugate transvections cross the exact two-generator separation boundary

## Statement

Let
\[
 V=\Gamma(3)\le SL_3(\mathbb Z),\quad
 b=I+3E_{12},\quad u=I+3E_{21},\quad
 H=\langle b\rangle,\quad T=\langle u\rangle,
\]
and let \(c=I+3E_{13}\), \(z=I+3E_{32}\).
Use actual integer-matrix group operations and the commutator convention \([x,y]=xyx^{-1}y^{-1}\).
Put
\[
        s_1=c^{-1}uc,\qquad s_2=z^{-1}uz,\qquad g=b^{-1}ub,
        \qquad A=\langle s_1,s_2,g\rangle.
\]

1. Define the following words in the three generators alone:
   \[
   q=[s_1,s_2],\quad a'=s_1^{27}q,\quad d'=s_2^{27}q,
   \]
   \[
      \alpha=g a'g^{-1}(a')^{-10},\qquad
      \beta=g d'g^{-1}(d')^{-10}.
   \]
   Then
   \[
                    [\alpha,\beta]=I+3^{16}E_{12}=b^{3^{15}}\ne I.
   \]
   In particular \(\langle b^{3^{15}}\rangle\subseteq A\cap H\).
   This is not a claim that the displayed exponent is minimal or that this inclusion is equality.

2. This actual triple has no nonzero proper common invariant subspace over \(\mathbb C\).
   Its exact rank-one columns, rows and pairings are supplied in the argument; this assertion is only about the displayed triple.

3. The smallest number k of actual V-conjugates of u for which the universal separation condition
   \[
       H\cap h\langle t_1,\ldots,t_k\rangle h^{-1}=\{1\}
                        \quad\text{for all }h\in V
   \]
   can fail is three.
   The positive result for every pair is the accepted v6 theorem; assertion 1 supplies failure for the specified triple already at h equal to the identity.
   Hence every subgroup containing \(c^{-1}Tc,z^{-1}Tz,b^{-1}Tb\) fails the conjugate-intersection hypothesis of the common-subgroup extraction method.

The failure of that sufficient group-separation method does not disprove cyclic Schur descent for three outer support labels and supplies no nonrational affiliated output or scaling-HNN canonical-rank counterexample.
The complete new argument is independently checked in the selected assessment below.

## Inputs

The [independently accepted two-transvection theorem](Yin_C_A0382_v6.md#decision-reviewed-two-transvection-descent) is used only for the exact universal positive statement with at most two labels, not to infer the new three-label word.
The [common-subgroup extraction theorem](Yin_C_A0382_v4.md#a-common-subgroup-injection-and-finite-coefficient-extraction) supplies the precise sufficient hypothesis whose failure is tested.
All new identities, signs, powers, the pairing matrix and the invariant-subspace calculation are proved directly over the indicated integer matrices.
No computation program, word-ball search, source classification of three-generator groups or characteristic-changing representation is an input.

## Argument

### Scope and fixed positive input

Let
\[
 V=\Gamma(3)\le SL_3(\mathbb Z),\quad
 b=I+3E_{12},\quad u=I+3E_{21},\quad
 H=\langle b\rangle,\quad T=\langle u\rangle.
\]
Write \(e_{ij}(t)=I+tE_{ij}\), and use the commutator convention
\([x,y]=xyx^{-1}y^{-1}\).
All groups in this note are actual subgroups of V represented by these integer matrices.

The independently accepted [two-transvection result](Yin_C_A0382_v6.md#decision-reviewed-two-transvection-descent) says that for every \(w_1,w_2,g\in V\),
\[
 H\cap g\langle w_1^{-1}uw_1,w_2^{-1}uw_2\rangle g^{-1}=\{1\}.
                                                               \tag{1}
\]
Its three cases use the two scalar pairings, covering simultaneous vanishing, exactly one zero and two nonzero pairings.
This note does not repeat that classification.
It supplies a complete finite-word obstruction for three specified conjugates and interprets its precise scope.
The complete new deduction is covered by the independent finding selected below.

### Three actual generators and an explicit word

Put
\[
 c=e_{13}(3),\qquad z=e_{32}(3),\qquad
 s_1=c^{-1}uc,\quad s_2=z^{-1}uz,\quad g=b^{-1}ub,
 \qquad A=\langle s_1,s_2,g\rangle.
\]
The three conjugating labels c,z,b belong to V.
Direct multiplication gives
\[
 s_1=u a,\qquad a=e_{23}(9),\qquad
 s_2=u d,\qquad d=e_{31}(-9),
\]
\[
 g=\begin{pmatrix}-8&-27&0\\3&10&0\\0&0&1\end{pmatrix},
 \qquad
 g^{-1}=\begin{pmatrix}10&27&0\\-3&-8&0\\0&0&1\end{pmatrix}.
                                                               \tag{2}
\]
The matrices a and d commute with u, since the relevant products with \(E_{21}\) vanish in both orders.
Their own commutator satisfies
\[
 q:=[s_1,s_2]=[a,d]
     =e_{21}(-81)=u^{-27}.                                  \tag{3}
\]
For the sign and coefficient in (3), \(E_{23}E_{31}=E_{21}\), the reverse product is zero, and this resulting matrix unit annihilates both original matrix units on both sides.
The commutator therefore has coefficient \(9(-9)=-81\), with no higher correction.

Although u,a,d are convenient ambient expressions, the following elements are words in the three generators of A alone:
\[
                a'=s_1^{27}q,
                \qquad d'=s_2^{27}q.
\]
By commutation with u and (3),
\[
                     a'=a^{27}=e_{23}(243),\qquad
                     d'=d^{27}=e_{31}(-243).                 \tag{4}
\]
In particular no assumption that u itself belongs to A is used.
Define two further words in A, in the indicated orders,
\[
           \alpha=g a'g^{-1}(a')^{-10},\qquad
           \beta=g d'g^{-1}(d')^{-10}.                       \tag{5}
\]
The columns and rows of (2) give
\[
 gE_{23}g^{-1}=-27E_{13}+10E_{23},\qquad
 gE_{31}g^{-1}=10E_{31}+27E_{32}.
\]
Thus
\[
 ga'g^{-1}=I-6561E_{13}+2430E_{23},
 \qquad (a')^{-10}=I-2430E_{23},
\]
\[
 gd'g^{-1}=I-2430E_{31}-6561E_{32},
 \qquad (d')^{-10}=I+2430E_{31}.
\]
The two off-diagonal matrix units on each displayed line annihilate one another in both orders.
Multiplying the exact factors in (5) therefore gives
\[
                         \alpha=e_{13}(-6561),\qquad
                         \beta=e_{32}(-6561).                \tag{6}
\]
Finally \(E_{13}E_{32}=E_{12}\), the reverse product is zero, and the same no-higher-correction calculation gives
\[
 \begin{split}
 [\alpha,\beta]
     &=e_{12}(6561^2)\\
     &=e_{12}(43046721)
       =e_{12}(3^{16})
       =b^{3^{15}}
       =b^{14348907}\ne I.                                 \tag{7}
 \end{split}
\]
Equations (3)--(5) define the entire finite word using only \(s_1^{\pm1},s_2^{\pm1},g^{\pm1}\), their integer powers and the stated commutator convention.
They are a reproducible exact certificate with no word-ball enumeration, numerical approximation or native computation premise.
In particular
\[
                        \langle b^{3^{15}}\rangle\subseteq A\cap H.
                                                               \tag{8}
\]
No equality for A intersect H, or minimal positive exponent in that intersection, is claimed.

### The three rank-one directions and common invariant subspaces

For the actual labels \(w_1=c,w_2=z,w_3=b\), put
\[
 v_i=w_i^{-1}e_2,\qquad\alpha_i=e_1^{\mathsf T}w_i,
 \qquad s_i-I=3v_i\alpha_i,
\]
where \(s_3=g\).
Their exact columns and rows are
\[
 v_1=e_2,\quad v_2=e_2-3e_3,\quad v_3=e_2-3e_1,
\]
\[
 \alpha_1=e_1^{\mathsf T}+3e_3^{\mathsf T},\quad
 \alpha_2=e_1^{\mathsf T},\quad
 \alpha_3=e_1^{\mathsf T}+3e_2^{\mathsf T}.
\]
Both triples span their three-dimensional complex spaces.
The full pairing matrix is
\[
                    (\alpha_i v_j)_{i,j=1}^3
                       =\begin{pmatrix}
                         0&-9&-3\\
                         0&0&-3\\
                         3&3&0
                         \end{pmatrix}.                    \tag{9}
\]
Thus the first pair has exactly one vanishing cross pairing, while each of the other pairs has two nonzero cross pairings, matching the corresponding cases of the accepted two-generator theorem.
Each pair is covered by (1), despite the word (7) for all three.

This particular triple has no nonzero proper common invariant complex subspace.
Indeed, let W be a nonzero invariant subspace and take a nonzero vector x in W.
Since the rows \(\alpha_i\) span the dual space, some \(\alpha_i x\ne0\), and then
\((s_i-I)x=3(\alpha_i x)v_i\) puts \(v_i\) in W.
The nonzero entries of (9) propagate this containment to every v_j: from v_1 one obtains v_3 and then v_2, from v_2 one obtains v_1, and from v_3 one obtains both v_1 and v_2.
Since the columns span the whole space, W is the whole space.
This calculation describes the displayed example only; it is not a classification of all three-conjugate subgroups or a general criterion for their intersection with H.

### Exact boundary of the common-subgroup test

Combining (1) with (8), the smallest number of actual V-conjugates of u needed for failure of the universal property
\[
        H\cap h\langle t_1,\ldots,t_k\rangle h^{-1}=\{1\}
                    \quad\text{for all }h\in V
\]
is three.
The theorem for at most two allows arbitrary labels and conjugators; the specified triple fails already for h equal to the identity.
This is an exact two/three boundary for that sufficient group-separation mechanism.

For an outer right support consisting of the three labels \(\{c,z,b\}\), the cyclic coefficient subgroups are exactly
\(c^{-1}Tc,z^{-1}Tz,b^{-1}Tb\).
Every subgroup of V containing all three also contains A and hence the nonzero power of b in (7).
Therefore no common subgroup containing those three cyclic subgroups can meet the conjugate-intersection hypothesis of the [common-subgroup extraction theorem](Yin_C_A0382_v4.md#a-common-subgroup-injection-and-finite-coefficient-extraction).
This conclusion concerns any group-valued enlargement used by that test, not only the minimal generated subgroup.
Removing any one of the three labels leaves a pair covered by v6.

The failure of that sufficient test does not exhibit a nonrational element \(a-BrC\) in U(H), disprove cyclic Schur descent for three labels, or give a nonzero kernel of the scaling-HNN tensor map.
No choice of such a,B,r,C producing a counterexample has been made.
A different coefficient-extraction or matrix mechanism can remain possible for the same support.
The original all-group, all-complex-matrix A0001 contract and the scaling-HNN canonical-rank gap remain unresolved.

## Assessment history

### Decision three-transvection-boundary-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-02T14:47 |
| status | open |
| reason | The explicit three-generator word, complete integer-matrix calculation, fixed-triple invariant-subspace analysis and exact two/three boundary await independent whole-chain inspection; cyclic descent itself is not refuted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The exact word and nontrivial target power, irreducibility of this fixed triple, and the sharp number of conjugate generators for failure of universal subgroup separation, with no descent-counterexample conclusion. |
| argument | [Argument](#argument) | Every sign and multiplication order, internal word definitions without presuming u belongs to A, the two conjugation cancellations, final commutator, explicit pairing matrix and invariant-subspace propagation, and the exact limitation for the common-subgroup test. |
| dependency | [Accepted arbitrary-pair theorem](Yin_C_A0382_v6.md#decision-reviewed-two-transvection-descent) | Only the full separation conclusion for every two actual conjugates and every vertex conjugator, giving the lower bound of three; its established proof is not repeated as new evidence. |
| dependency | [Common-subgroup extraction interface](Yin_C_A0382_v4.md#a-common-subgroup-injection-and-finite-coefficient-extraction) | Only the exact conjugate-intersection hypothesis and the distinction between its failure and failure of cyclic affiliated descent. |

### Decision reviewed-three-transvection-boundary

| Field | Value |
| --- | --- |
| date | 2026-12-02T14:56 |
| status | proved |
| reason | Independent whole-proof review verifies the complete internal word, exact integer coefficients, irreducibility of the fixed triple and the sharp two/three boundary for the sufficient subgroup-separation method; cyclic descent itself is not refuted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The exact word and nontrivial target power, irreducibility of this fixed triple, and the sharp number of conjugate generators for failure of universal subgroup separation, with no descent-counterexample conclusion. |
| argument | [Argument](#argument) | Every sign and multiplication order, internal word definitions without presuming u belongs to A, the two conjugation cancellations, final commutator, explicit pairing matrix and invariant-subspace propagation, and the exact limitation for the common-subgroup test. |
| dependency | [Accepted arbitrary-pair theorem](Yin_C_A0382_v6.md#decision-reviewed-two-transvection-descent) | Only the full separation conclusion for every two actual conjugates and every vertex conjugator, giving the lower bound of three; its established proof is not repeated as new evidence. |
| dependency | [Common-subgroup extraction interface](Yin_C_A0382_v4.md#a-common-subgroup-injection-and-finite-coefficient-extraction) | Only the exact conjugate-intersection hypothesis and the distinction between its failure and failure of cyclic affiliated descent. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0329_v1.md#whole-three-transvection-finding) | Entire statement and argument, all direct dependency interfaces, the exact comparisons and every stated remaining limit. |

## Current assessment

[Selected decision](#decision-reviewed-three-transvection-boundary)
