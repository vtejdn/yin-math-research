---
author: Yin
---

# Arbitrary complex coefficient pencils on real Wigner inputs under the positive frame condition

<a id="statement"></a>
## Original real upper laws, unrestricted complex coefficient matrices

For the [matrix determinant task](../tasks/Yin_T_F0013_v1.md#contract), let \(D,A_1,\ldots,A_g\) be arbitrary complex \(q\)-square matrices, \(q\) fixed, and suppose
\[
  \inf_{\|f\|=\|e\|=1}\sum_{j=1}^g |f^*A_j e|^2>0
                \quad (f,e\in\mathbb C^q).
\]
Let \(L_N=D\otimes I_N+\sum A_j\otimes W_{j,N}\) with independent **real symmetric** original Wigner colors, fixed centered unit-variance upper laws, genuine independent centered real diagonals of finite second moments, and arbitrary coupling across dimensions.
Then \((qN)^{-1}\log|\det L_N|\) converges in probability through all dimensions and almost surely along all dyadics to the finite value \((\operatorname{tr}_q\otimes\tau)\log|D+\sum A_js_j|\).
Its full almost-sure limsup equals this value under each coupling.
In particular the drift may include an arbitrary prescribed complex spectral shift.
The [companion planar-frame result](Yin_C_F0385_v2.md#statement) already treats arbitrary complex coefficients when a spanning active group has genuinely planar upper laws.
Here every fresh coordinate above and below a physical pair is the same real number.

<a id="argument"></a>
## Four auxiliary tuples and their stabilizer

Choose real \(t_j\) such that \(M=D+\sum t_jA_j\) is invertible, possible by the [maximal-rank argument](Yin_C_F0385_v1.md#algebra).
After multiplying on the left by \(M^{-1}\), write \(B_i=M^{-1}A_i\) and \(D'=I-\sum t_jB_j\).
This fixed transformation preserves a positive coefficient frame.
It suffices to prove convergence for the normalized pencil: restoring the original adds \(\log|\det M|/q\) to both finite and free normalized logs.
The tuple \(B\) is transitive, meaning \(\operatorname{span}_{\mathbb C}\{B_i e\}=\mathbb C^q\) for each nonzero \(e\).
It generates \(M_q(\mathbb C)\) as a complex algebra, and its nonempty words span the whole algebra, by the [finite-dimensional transitivity proof](Yin_C_F0385_v1.md#algebra).

Consider simultaneous equivalence, by one complex similarity for all indices, among the four tuples
\[
                        B,\quad B^\mathsf T,\quad\bar B,\quad B^*.
\]
Conjugation and elementwise application of transpose to the tuple induce commuting involutions of its similarity classes; for transpose, the transformed change of basis is the inverse transpose.
Consequently the stabilizer of the first class is a subgroup of this group of order four.
The four tuples all generate full matrix algebras, since transitivity also holds for the transposes and conjugates by the positive frame and exchange of the test vectors.
On representatives of inequivalent classes, the linear span of all tuples of nonempty word values is their full direct sum.
To see this, the kernels of the surjections from the unital free algebra to their matrix algebras are maximal two-sided ideals.
Equal kernels give a matrix-algebra automorphism, which is an inner similarity by its action on matrix units, as in the [two-tuple proof](Yin_C_F0385_v2.md#argument).
Distinct kernels are pairwise comaximal. For any one summand the product of the other kernels is contained in their intersection and maps onto the chosen whole matrix algebra, proving surjectivity onto the direct sum.
The nonempty-word ideal maps onto a two-sided ideal there surjecting to every factor, so its image is again the whole sum.

<a id="forms"></a>
## Real, symmetric, Hermitian and quaternionic forms

If \(B\) is equivalent to \(B^\mathsf T\), take a nonsingular \(S\) with \(B_i^\mathsf T S=SB_i\).
Its intertwiner space is one dimensional by the full matrix algebra, and transposition gives \(S^\mathsf T=\pm S\).
The minus sign would make all \(SB_i\) skew symmetric and \(e^\mathsf T SB_i e=0\) for every \(i\) at every nonzero \(e\), contradicting transitivity.
Thus \(S\) and all \(SB_i\) are symmetric. Left multiplication by \(S\) makes the drift \(S-\sum t_jSB_j\) symmetric as well.
If instead \(B\) is equivalent to \(B^*\), the same one-dimensional intertwiner argument using adjoints makes \(S\) Hermitian after multiplication by a fixed scalar phase.
The resulting coefficients and drift are all Hermitian.

If \(B\) is equivalent to \(\bar B\), it admits an invertible antilinear intertwiner \(T\) commuting with all \(B_i\).
Its square is a scalar by irreducibility and the scalar is real since \(TT^2=T^2T\).
Scaling \(T\) gives \(T^2=I\) or \(-I\).
For \(+I\) a real basis of fixed vectors puts the tuple and drift into real form, and the [real nonselfadjoint theorem](Yin_C_F0385_v2.md#statement) applies.
For \(-I\) use a complex basis in pairs \(v,Tv\). Such pairs are independent; continuing on the quotient by their invariant span gives the whole basis.
In it \(T=\kappa=J\,\mathrm{conj}\), where \(J\) is real orthogonal, skew symmetric, with square \(-I\).
Thus \(q\) is even and the transformed tuple and drift are quaternionic linear, meaning \(C=J\bar C J^{-1}\).
Auxiliary similarity retains the positive frame and does not change the determinant.
Physical site matrices with real entries commute with this same \(\kappa\) acting on channel space and complex conjugation on the whole array.

In the last quaternionic form, if there is another stabilizing involution, the whole group stabilizes the tuple.
Use the transpose intertwiner from above.
The map \(S\mapsto J\bar S J^{-1}\) takes its complex line into itself, since \(B_i^\mathsf T\) is quaternionic linear also.
On that line it is an antilinear involution. Taking \(S+\kappa S\kappa^{-1}\), or \(i(S-\kappa S\kappa^{-1})\) when the former is zero, gives a nonzero, hence nonsingular, symmetric quaternionic intertwiner.
Left multiplication therefore puts *simultaneously* all coefficients and the drift in the symmetric quaternionic form.
Each fixed left multiplier adds only the corresponding fixed normalized log determinant to the comparison. The normalized word generators after any such multiplication are the same \(B_i\), up to a common similarity from the basis changes; for transposed or adjointed coefficients their normalized generators are likewise similar to \(B_i^\mathsf T,B_i^*\).
For example \((M^\mathsf T)^{-1}A_i^\mathsf T=(A_iM^{-1})^\mathsf T\) is similar to \(B_i^\mathsf T\).
Hence these changes do not alter which classes are distinct.

<a id="observations"></a>
## Real physical probes and the reflected inverse

Use the currently transformed coefficients \(A_i,D\) in this paragraph, and write \(G=(D+\sum A_i s_i)^{-1}\) in the affiliated free field, whose existence and finite log follow from the coefficient frame and the [middle singular estimate](Yin_C_F0187_v3.md#statement).
For an auxiliary test \(C\) the functional on a quadratic output is \(\Re\operatorname{Tr}(C^*Q)\).
At old physical sites \(r,s\), using real components in colors \(j,k\), the polarized output before taking a real part is \(A_j G_{rs} A_k+A_k G_{sr} A_j\).
All four representations involve the same true variables because the physical matrices are real symmetric.
In the real Fock basis, or in this actual finite basis, its real scalar kernel is, up to a common positive factor, the physical entry of
\[
\begin{split}
 &\operatorname{Tr}_q(C^* A_j G A_k)
 +\operatorname{Tr}_q(\bar C A_j^\mathsf T G^{\mathsf T} A_k^\mathsf T)\\
 &+\operatorname{Tr}_q(C^\mathsf T\bar A_j\bar G\bar A_k)
 +\operatorname{Tr}_q(C A_j^* G^* A_k^*).
\end{split}                                                                    \tag{1}
\]
Here the full transpose \(G^{\mathsf T}\) has pencil coefficients \(D^\mathsf T,A_i^\mathsf T\) and \(\bar G\) those of \(\bar D,\bar A_i\). The transpose in (1) interchanges both the physical indices and the channels.
If, for all \(j,k\), the real kernels (1) are scalar, their nonconstant formal coefficients at the invertible real substitution vanish.
Expanding the genuine four inverses gives, for the first term, \(\operatorname{Tr}(C^* A_j U M^{-1} A_k)\) with \(U\) the normalized word in \(B_i\); the other terms use the corresponding reflected words and constants.
Whenever the first term can be isolated in a simple summand of that representation, it follows that \(M^{-1}A_k C^* A_j=0\) for every \(j,k\).
Taking twice an invertible linear combination of the \(A_j\), which exists by transitivity, forces \(C=0\).
The free identities and their word expansions are justified on nilpotent letter shifts as in the [original kernel test](Yin_C_F0385_v1.md#algebra).

Here is the output space in which this isolates every nonzero real functional, with the real Hilbert-Schmidt pairing.
Averaging and adding reflected terms in this list only changes fixed positive factors.

* If the four classes are different, use every \(C\in M_q(\mathbb C)\). The direct-sum calculation isolates the first term of (1).
* If only the transpose stabilizes, use the symmetric form and all complex symmetric \(C\). Transposing the swapped trace makes it exactly the first term, and its complex conjugate belongs to the distinct conjugate representation. The same separation works.
* If only the adjoint stabilizes, use the Hermitian form and Hermitian \(C\). The swapped term is the complex conjugate of the first, so its real pairing is precisely the real part of that first kernel. The other conjugate class is distinct, giving the same conclusion.
* With quaternionic structure only, use all quaternionic-linear \(C\). Each physical matrix block \(A_jG_{rs}A_k\) is quaternionic linear; its pairing with \(C\) has real trace. Rewriting the swapped trace by adjoint gives the first term and the last of (1). The two classes \(B,B^*\) are distinct, so the first can be isolated.
* In the simultaneous symmetric quaternionic form use \(C\) in that intersection. The trace is real by quaternionic structure, and transpose of the swap gives precisely the first trace by symmetry. It is the only term to test.

Together with the real form already settled, these cases exhaust the stabilizers of a group of order four.
In each case the actual matched physical outputs *lie* in the indicated real space.
For the symmetric and Hermitian cases this follows by transposition or adjunction on both slots of the symmetric polarization; for the quaternionic cases it follows also from reality of the probes.
The same structural identities hold for a top singular inverse after a strict gap cut: conjugating both singular frames, transposing the SVD, or pairing its quaternionic singular columns gives the corresponding transformed inverse.
Thus they hold exactly on the finite matrices used below.

<a id="terminal"></a>
## Original one-site and paired quaternionic terminal volumes

The [two principal trims and delocalization of both singular frames](Yin_C_F0385_v2.md#terminal) use the positive complex coefficient frame, finite second moments and original Hermitian row correlations.
Their middle and rectangular inputs permit complex coefficients on real upper laws.
In a real Gaussian test for one supported fresh column the total squared modulus of a complex linear observation is the sum of those of its real coordinates; either its real or imaginary part has at least half the total variance.
This gives the same projected frame lower bounds on both sides.
At the [bounded old panels](Yin_C_F0385_v1.md#panels) each nonzero test within the stated output space now has a nonscalar *real-valued* matched kernel, by (1) and the classification.
In particular the large bilinear direction between distinct position panels can be detected by real input probes. Its real part was already incorporated in (1).
The independent original real arrays and the old deterministic physical panels have the required joint bounded moments exactly as in the real branch; the extra complex constants only enter the finite words.
The bounded inverse regularization, fixed-height concentration, low-rank deletions, compact test sphere and matched convex output argument apply inside this fixed real space.
Because every finite matched output is in that same space, this produces an exact fixed ball there, allowing the same real targets in the [terminal boxes](Yin_C_F0385_v2.md#terminal).

For the nonquaternionic cases take \(I-e_1e_1^*\) for the initial target and \(I\) for the regular one, both in the relevant symmetric, Hermitian or unrestricted space.
The two simultaneous bottom frames and one active channel per new site then give precisely the initial and regular comparison in the preceding proof.

For quaternionic forms fix a standard pair \(e,\kappa e\) of real coordinate vectors up to sign. Take
\[
           I-ee^*-(\kappa e)(\kappa e)^*,\qquad I
\]
as the initial and regular targets.
They are in the symmetric quaternionic intersection as well as in the quaternionic space.
The SVD of every old quaternionic-linear matrix can use paired quaternionic orthonormal frames on both sides.
Indeed \(L^*L\) commutes with the antiunitary \(\kappa\), its eigenvectors pair orthogonally with their \(\kappa\) images, and \(L\) transports each positive pair together to the left singular space. At a zero singular value complete both kernels with paired bases.
All singular values have even multiplicity, so the largest **strict** relative gap before the logarithmic cutoff has even bottom multiplicity \(r\); the possibility \(r=0\) costs no initial step.
Use \(l=r/2\) simultaneous fresh sites, with two active columns at each.
For each successive test project off the earlier paired columns on the left and the right, which leaves quaternionic subspaces.
Use one formal real Gaussian probe for both observations as above. Both first residual columns have modulus at least \(cN^{-5/2}\) in a suitable direction, and the probe has bounded polynomial norm, with positive joint probability by the union bound.
Their second columns are the orthogonal \(\kappa\)-partners of equal norm in each remaining quaternionic frame. Thus the two active volumes in both frames are at least \(N^{-Cr}\).
The construction uses no independent choice for the partner of a column.

Use four early slots per initial site, reproducing the left and right projected data for both active columns from the same probe.
Fill \(q-2\) complementary late pairs by the first target, each time nulling both old linear lists and the earlier unmatched terms as in the [two-active-column polarization](Yin_C_F0362_v9.md#many-power-boxes).
If \(q=2\) no complementary late pairs are needed.
At zero old bottom only the two active rows and columns per site remain; their determinant coefficient is the two nonzero active-frame determinants times fixed factors.
Equivalently in the early homogeneous term substitute the same test vector into all four early slots at that site: this gives \(4!\) times its diagonal evaluation. Sparse replacement preserves these exact lists in distinct supported boxes.
There are still exactly \(4+2(q-2)=2q\) slots per site and at most \(2H\) initial sites. The [fixed-degree original-column estimate](Yin_C_F0385_v1.md#return), the largest-gap error, regular single-site test with \(I\), and summable dyadic bounds are unchanged with these fixed constants.
The actual comparison loses only \(O_q(H^3\log N/N)\) beyond the established trimmed product.
This proves the stated original probability and almost-sure conclusions.

The simultaneous use of antilinear classification, genuine real inputs and paired terminal frames builds on the coefficient-frame and two-active-site proofs cited above. The quaternionic normal forms and paired construction were also worked out by a research delegate during assembly of this argument.

## Current assessment
[Selected decision](#decision-real-four-forms-reviewed)

## Assessment history

### Decision real-four-forms-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:33 |
| status | open |
| reason | Classifying the four reflected coefficient tuples suggests full terminal detection for complex pencils on real Wigner colors, including paired physical volumes in the quaternionic forms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Complex coefficients on real inputs](#statement) | All complex coefficients with positive full frame, real bare-variance upper laws, genuine diagonals, arbitrary coupling and three convergence modes. |
| argument | [Simultaneous representation classes](#argument) | Complex irreducibility, finite word ideals and four reflected classes. |
| support | [Auxiliary forms](#forms) | Bilinear, Hermitian, real and quaternionic intertwiners including simultaneous symmetric quaternionic normalization. |
| support | [True supported observations](#observations) | Four real-probe kernels, full detection in each actual output space and finite singular-frame identities. |
| support | [Actual paired terminal](#terminal) | Both original singular frames, two active quaternionic columns and the original fixed-degree return. |

### Decision real-four-forms-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:36 |
| status | proved |
| reason | The four reflected representations determine the exact physical output space on real inputs. Paired quaternionic terminal volumes handle the even-multiplicity forms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Positive frame on real original colors](#statement) | Arbitrary complex square matrices including the drift, bare variance, all-size probability and whole-dyadic convergence under each coupling. |
| argument | [Reflected coefficient algebra](#argument) | Four similarity classes, comaximal kernels and isolation by nonempty words. |
| support | [Genuine paired terminal](#terminal) | Shared real observations on both frames, paired columns, sparse polarization and original determinant return. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0389_v4.md#four-forms-real-input) | Reflection formulas, all stabilizer cases, quaternionic normalization, rank parity and the two-active volume including q=2. |
