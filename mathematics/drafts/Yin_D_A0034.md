---
author: Yin
---

# DoS: Mixed three-adic representations of the congruence double

## Objective and current finding

The original [A0001 contract](../tasks/Yin_T_A0001_v1.md#contract) concerns all complex matrices over all torsion-free groups.
This bounded investigation concerns its actual cyclic double
\[
 V=\Gamma(3)\le\mathrm{SL}_3(\mathbb Z),\qquad
 G=V_1*_{\langle b\rangle}V_2,\qquad
 b=I+3E_{12},\quad a=I+9E_{13}.
\]
The [source application](../ledger/Yin_L_A0001_v2.md#consequences-in-the-actual-regular-representation) already gives complex strong Atiyah for both vertices and for \(\Gamma(6)\).
Repeating an endpoint construction whose only unknown input belongs to a vertex does not address the remaining mixed group.

No additional universal-localization theorem applicable to this double was obtained in the source comparison below.
There is a different, still provisional representation route: map the whole double to subgroups of torsion-free analytic pro-three groups and test whether a growing family separates its nonidentity elements.
A six-dimensional exact test separates a mixed word that every natural three-dimensional centralizer twist kills.
It does not prove the required separation for all words, and its own explicit family still has a nontrivial kernel.

## Source comparison: actual closures do not identify the universal map

The [JZ19 closure conventions](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) distinguish actual division and rational closures from the abstract universal localization.
Once the actual division closure is a division ring, equality of the two actual closures follows; injectivity of the abstract universal map is a further assertion.

In [LL18, published edition](https://msp.org/akt/2018/3-1/akt-v3-n1-p02-s.pdf), equation (2.1), printed p. 41 / PDF p. 10, gives the canonical epimorphism to the rational closure.
Definition 2.4, printed p. 44 / PDF p. 13, names its bijectivity property (UL).
Theorem 2.14, printed p. 48 / PDF p. 17, requires the specified normal subgroup to belong to the class \(\mathcal X\), as well as a division-closure hypothesis.
Here \(\mathcal X\) is generated from finitely generated free groups and amenable groups by the stated extension and directed-union operations.
Theorem 2.17, printed p. 49 / PDF p. 18, supplies (ULA) for torsion-free groups in Linnell's class \(\mathcal C\).
No membership argument putting the present vertex into those sufficient classes is supplied here; three-adic analytic subgroup coverage is not a hypothesis of those localization results.

The [Rei06 inspection](../audits/literature/Rei06/Yin_U001.md#actual-localization-theorem) has the same relevant class restriction for the known actual localization theorem.
The [C370 conditional extension](../claims/Yin_C_A0370_v4.md#consequence-for-the-research-route) therefore still lacks its vertex universal-localization identifications and compatible actual global division/localization input.

The retained [SP25 v2](../literature/pdf/SP25--arxiv-v2.pdf#page=12), Theorem 2.17 on PDF p. 12, assumes a left hereditary source, an epic map to a semisimple target, the specified faithful rank on finitely generated projectives, and the exact equation \(\operatorname{Tor}_1^R(S,S)=0\).
It cannot establish that same Tor vanishing by itself.
Conjecture 7.1 on PDF pp. 28--29 isolates the corresponding unresolved infinite-edge condition for the actual affiliated algebra.
Thus neither replacing the actual closure by an abstract field nor invoking that recognition theorem with the desired Tor equation as a premise closes the present gap.

These are selected statement and applicability checks, not a complete new proof audit of LL18 or SP25.
They justify looking for a source of mixed-group information that does not begin by identifying the global division closure.

## Candidate: whole-group maps to known analytic groups

Let \(\rho:V\to K_d=I+3M_d(\mathbb Z_3)\) be an integral polynomial representation restricted to \(V\), and choose
\[
 T\in K_d\cap C_{\mathrm{GL}_d(\mathbb Q_3)}(\rho(b)).
\]
The assignments
\[
 \phi_{\rho,T}(v_1)=\rho(v),\qquad
 \phi_{\rho,T}(v_2)=T\rho(v)T^{-1}
\]
agree on the entire edge subgroup and therefore define a homomorphism on \(G\).
Its image \(H_{\rho,T}\) lies in \(K_d\).
The same entry-valuation argument as in [L1 v2](../ledger/Yin_L_A0001_v2.md#the-containing-pro-three-group), with \(3\) replaced by \(d\) only in the matrix size, proves that \(K_d\) is a torsion-free three-adic analytic pro-three group.
The [JZ19 corollary](../audits/literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) consequently gives complex strong Atiyah for the underlying discrete image group.
Reduction modulo powers of three separates its elements, so each image is residually finite and hence sofic.

This differs from the finite auxiliary regular twists used in C121 and C170.
Those twists retain \(\lambda_G\) in the original factor and prove ranks by analytic corner estimates.
Here the objects are quotient images of the entire group, and the missing information is whether their kernels jointly vanish.
No finite-dimensional matrix trace is identified with the regular trace of \(G\).

### Conditional return to the original rank problem

Suppose that every nonidentity \(w\in G\) survives at least one such homomorphism, allowing the dimension, representation and twist to depend on \(w\).
For each finite word ball, take the direct product of finitely many image maps that separate its nonidentity words.
Block-diagonal sums realize that product in another \(K_D\), so the resulting image still has complex strong Atiyah.
The marked image groups then converge to \(G\).
By [JZ19, Corollary 1.4](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions), journal printed p. 470 / PDF p. 7, their regular ranks converge for every fixed finite complex word matrix.
Every approximating rank is an integer in the same finite interval, hence so is the limit.
Thus this separation property would prove strong Atiyah for the double without an additional universal-localization comparison.

The separation property is unproved and may carry substantial difficulty.
It is a sufficient group-representation target, not an assumed fact, an equivalent reformulation established here, or a proof for arbitrary torsion-free groups.
The following probe only changes the feasibility assessment of one proposed representation family.

## Exact probe: natural representations lose a mixed word

Let \(T\in\mathrm{GL}_3(\mathbb Q_3)\) commute with \(b\).
Equating \(TE_{12}=E_{12}T\) gives
\[
 T=\begin{pmatrix}r&s&u\\0&r&0\\0&v&w\end{pmatrix},
 \qquad rw\ne0.
\]
The first column of \(T\) and the last row of \(T^{-1}\) yield
\[
 TE_{13}T^{-1}=-\frac{v}{w}E_{12}+\frac{r}{w}E_{13}.
\]
This commutes with \(E_{13}\), and both possible products of the two nilpotent increments are zero.
Consequently \(a\) and \(TaT^{-1}\) commute for every such \(T\).
Write \([g,h]=ghg^{-1}h^{-1}\) for group commutators.
All natural-representation centralizer twists kill
\[
                         w_0=[a_1,a_2].
\]
The word \(w_0\) is nonidentity in \(G\): it is a reduced four-syllable amalgam word, because no nonzero power of \(a\) belongs to \(\langle b\rangle\).

Taking direct copies of the natural representation does not fix this defect.
For \(r\) copies, group the basis by the three original coordinates.
The centralizer of \(I_r\otimes E_{12}\) consists of invertible block matrices
\[
 T=\begin{pmatrix}R&S&U\\0&R&0\\0&W&Z\end{pmatrix}.
\]
Conjugating \(I_r\otimes E_{13}\) gives a matrix supported only in block positions \((1,2)\) and \((1,3)\).
It still multiplies the original \((1,3)\) block to zero in either order.
Hence this entire repeated-natural family has the same obstruction, regardless of the dimension or chosen parameters.

## Exact probe: a symmetric square retains the word

Take \(\rho=\operatorname{Sym}^2\) on the ordered integral basis
\[
                 (x^2,xy,xz,y^2,yz,z^2).
\]
Here \(x,y,z\) denote the standard basis vectors, and products denote symmetric tensors, so \(a\) sends \(z\) to \(z+9x\) and \(b\) sends \(y\) to \(y+3x\).
Use \(e_{ij}\) for the six-by-six matrix units.
Direct substitution gives
\[
 A=\rho(a)=I+9e_{13}+9e_{25}+18e_{36}+81e_{16},
\]
\[
 B=\rho(b)=I+3e_{12}+6e_{24}+9e_{14}+3e_{35}.
\]
Set \(U=e_{64}\) and \(T_t=I+tU\).
We have \(U^2=0\), \(UB=BU=U\), and \(T_t^{-1}=I-tU\).
Thus every \(T_t\) commutes with \(B\).
Also \(UA=U\), \(AU=U+18e_{34}+81e_{14}\), and \(UAU=0\), so
\[
 A_t=T_tAT_t^{-1}=A-t(18e_{34}+81e_{14}).
\]
Since \(Ae_{34}-e_{34}A=9e_{14}\) and \(Ae_{14}=e_{14}A\),
\[
                   AA_t-A_tA=-162t e_{14}.
\]
The fourth row of both \(A^{-1}\) and \(A_t^{-1}\) is the fourth coordinate row.
Multiplication by those inverses therefore gives the exact group commutator
\[
                    [A,A_t]=I-162t e_{14}.                 \tag{1}
\]
For \(t=3\), all matrices belong to \(K_6\), and (1) is nonidentity.
The integral polynomial action sends every \(v\equiv I\pmod3\) to \(\rho(v)\equiv I\pmod3\), and conjugation by \(T_3\in K_6\) preserves \(K_6\).
Hence this is an actual homomorphism of the whole original double into a known strong-Atiyah image group, detecting \(w_0\).

The same one-parameter family still has a kernel on the free subgroup generated by \(a_1,a_2\).
The matrix \(e_{14}\) commutes with \(A\) and \(A_t\), so \([[a_1,a_2],a_1]\) is killed for every \(t\).
That is a nonidentity free-group word, since the amalgam normal form makes \(\langle a_1,a_2\rangle\) free of rank two.
There is no claim that one six-dimensional image is faithful, or that detecting \(w_0\) alone gives new integrality coverage.

## Next discriminating investigation and allocation recommendation

The constant natural representation and all its direct copies should be excluded from a proposed separating family.
The symmetric-square example shows that changing the algebraic representation can remove their specific obstruction while retaining a whole-group map into a known analytic class.
The next investigation should test whether the full centralizer, together with a small range of higher symmetric powers or other integral polynomial representations, can detect a word beyond the first commutator layer.

One precise target is
\[
 w_1=[[a_1,a_2],[a_1^2,a_2]].
\]
Writing \(x=a_1\), \(y=a_2\), \(X=x^{-1}\), \(Y=y^{-1}\), its freely reduced spelling is
\[
                     xyXYxxyXYXyxxYXX,
\]
which is nonempty.
The displayed six-dimensional family kills it, because its commutator subgroup on these two generators is central.
Search for one exact \(\rho,T\) with \(T\equiv I\pmod3\), \([T,\rho(b)]=0\), and \(\phi_{\rho,T}(w_1)\ne I\), or derive an exact common-kernel obstruction for the chosen bounded representation class.
An unsuccessful bounded search would not exclude all polynomial representations or all analytic image groups.

A positive result would justify investigating the general separation mechanism; it would still leave arbitrary mixed words, including other vertex elements, unhandled.
A structural obstruction shared by all such representations would instead eliminate this family from the proposed marked approximation and force a different representation class or a return to the exact cyclic-edge module question.
Do not invest in rank calculations on increasingly large endpoint families before deciding this information-loss question.

## Inspection limits

The scoped comparison on 2026-12-02 reused JZ19, Rei06 and C370, read the published LL18 passages listed above, and checked SP25 v2, Theorem 2.17 and Conjecture 7.1, in the retained original.
The complex marked-rank corollary was read directly in the retained JZ19 journal edition.
No new bibliography key was needed.
The two representation probes are direct algebraic calculations, self-checked here; no independent review or native finite search has yet been performed.
The proposed residual separation and the suggested test of \(w_1\) remain unexecuted research obligations.
