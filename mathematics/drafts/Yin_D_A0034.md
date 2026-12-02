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
The finite-coset representation route now maps the whole double to separating subgroups of torsion-free analytic pro-three groups.
The [accepted C376 theorem](../claims/Yin_C_A0376_v1.md#decision-reviewed-free-word-separation) now gives a complete direct separation argument for every nonidentity word in \(\langle a_1,a_2\rangle\), an all-parameter fixed-degree nilpotence bound, and a sharp degree-five certificate for a deeper commutator.
The [whole independent review](../audits/reviews/Yin_R_A0299_v1.md#whole-free-word-separation-and-sharp-degree-witness) covers that fixed result.
Its diagonal twists all kill the specified nonidentity double word \(s_1s_2^{-1}\), where \(s=I+3E_{21}\); that family cannot separate the whole double.
The larger full-centralizer family remains a distinct unresolved candidate.
The earlier six-dimensional calculation below retains the concrete obstruction and its first successful repair.
The subsequent [finite-coset construction](#finite-coset-quotients-give-a-candidate-for-the-whole-double) proves complex strong Atiyah on this particular double by a different image family.
Its complete general form is accepted in [C377](../claims/Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles), including the explicit congruence-double instance, with [independent whole review](../audits/reviews/Yin_R_A0304_v1.md#whole-proof-finding).
The continuing question below is the simultaneous construction for a finite graph of compatible vertex and edge groups.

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
The [C370 conditional extension](../claims/Yin_C_A0370_v4.md#consequence-for-the-research-route) therefore still lacks its vertex and global universal-localization identifications.
The global division property is now separately supplied by C377 and the standard torsion-free strong-Atiyah interface.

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

## Completed commutator test and the remaining separation question

The constant natural representation and all its direct copies should be excluded from a proposed separating family.
The symmetric-square example shows that changing the algebraic representation can remove their specific obstruction while retaining a whole-group map into a known analytic class.
The full-centralizer test beyond the first commutator layer has now returned a positive exact certificate.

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
The [full filtration argument](../claims/Yin_C_A0376_v1.md#the-complete-fixed-degree-obstruction) kills \(w_1\) for every centralizer twist in symmetric-power degrees at most four, with no bound on its parameters.
The [degree-five construction](../claims/Yin_C_A0376_v1.md#the-exact-fifth-degree-witness) detects it, with its complete integer witness and separate implementation retained in [J13](../computations/programs/Yin_J_A0013/readme.md).
The earlier finite filters sampled the full rational centralizer basis in degrees two and three; those unsuccessful samples alone were not an all-parameter exclusion.
The filtration proof supplied the reason to skip degree four and test degree five, where basis vector 10 gave an exact success.

The alternating-coefficient and diagonal-chain argument is retained in C376.
Its diagonal construction separates every free-subgroup word, with the symmetric-power degree chosen as the number of its alternating blocks.
All this family's twists preserve the full \(x,y\) block action and therefore kill \(s_1s_2^{-1}\) for \(s=I+3E_{21}\).
The [common-kernel proof](../claims/Yin_C_A0376_v1.md#a-fixed-kernel-for-every-diagonal-twist) is an actual limitation, not just missing evidence of faithfulness.

Consequently the next useful step must change the representation family while preserving the explicit free-word separation mechanism, or find a new exact mixed-group input.
The following elementary combined-twist probe tests that enlargement without assuming general separation.

### A combined twist detects a mixed commutator

This is a new direct development calculation, separate from the independent acceptance of C376.
Write \(A=\rho_k(a)\), \(B=\rho_k(b)\), \(S=\rho_k(s)\), and let \(T_0\) be any diagonal twist from C376.
Both \(A\) and \(T_0AT_0^{-1}\) commute with \(B\), while \(T_0\) commutes with \(S\).
Replacing \(T_0\) by \(T=B^nT_0\) therefore leaves the images of every word in \(F=\langle a_1,a_2\rangle\) unchanged.
For \(h=s_1s_2^{-1}\), however,
\[
                     \phi_{k,T}(h)=\rho_k([s,b^n]).
\]
At \(n=1\), the actual three-by-three matrix is
\[
 [s,b]=
 \begin{pmatrix}-8&27&0\\-27&91&0\\0&0&1\end{pmatrix}.
\]
It sends \(x^k\) to \((-8x-27y)^k\), so its symmetric power is nonidentity for every \(k\ge1\).
Thus the same combined choice can retain a selected free-word detection while detecting \(h\); this is not an inference from two incompatible quotient maps.

There is also a single exact test involving their commutator.
On \(W_2\), use the ordered basis \((x^2,xy,xz,y^2,yz,z^2)\) and
\[
                 T_0=\operatorname{diag}(4,4,4,4,4,1),
                 \qquad T=BT_0.
\]
Direct multiplication gives
\[
 \phi_{2,T}([a_1,a_2])=I+486E_{x^2,z^2}.
\]
Indeed \(A\) has entries \(9E_{x^2,xz}+9E_{xy,yz}+18E_{xz,z^2}+81E_{x^2,z^2}\) above the identity, and conjugation by \(T_0\) multiplies the last-column terms by four.
Their group commutator is exactly the displayed rank-one increment; all triple products of the relevant increments vanish.
Put \(C=\rho_2([s,b])\).
It fixes \(z^2\) and sends \(x^2\) to \(64x^2+432xy+729y^2\).
Consequently
\[
 \phi_{2,T}([[a_1,a_2],h])
 =I-30618E_{x^2,z^2}
      -209952E_{xy,z^2}
      -354294E_{y^2,z^2}\ne I.
\]
For this equality use
\([I+\lambda E,C]=I+\lambda(E-CEC^{-1})\);
both rank-one cross products vanish because their range contains no \(z^2\) component.
The map is defined on the whole original double, and \(T\equiv I\pmod3\), so its image is still in the covered three-adic group.
The nonidentity image also proves that the tested mixed word is nonidentity in \(G\).

Every diagonal family member kills \(h\), while every pure edge twist \(B^n\) gives equal images to \(a_1,a_2\).
Thus neither family alone detects this mixed commutator.
Their compatible product does.
This is a concrete feasibility result for the enlargement, not a proof of residual separation for arbitrary vertex syllables.
A useful continuation must test or prove a systematic separation property for the enlarged family, rather than infer it from this one calculation.
No additional finite search or global-separation proof was performed here.

Do not invest in rank calculations on increasingly large endpoint families before deciding this information-loss question.


## A fixed finite separation test and why it does not compose

For the natural three-dimensional representation, take the three twists
\[
               T=I,\qquad T=b,\qquad T=\Delta=\operatorname{diag}(4,4,1).
\]
They all centralize \(b\) and belong to \(I+3M_3(\mathbb Z_3)\).
Their block product \(\Phi\) is therefore one whole-double map to a covered nine-dimensional analytic group.
It is injective on each vertex and satisfies
\[
                   \Phi(V_1)\cap\Phi(V_2)=\Phi(\langle b\rangle).
\]
Indeed an equality \(\Phi(u_1)=\Phi(v_2)\) gives \(u=v\) from the identity twist, and then \(u\) commutes with both \(b\) and \(\Delta\).
The first condition writes \(u\) as
\[
       \begin{pmatrix}r&t&c\\0&r&0\\0&d&e\end{pmatrix}.
\]
The second gives \(c=d=0\).
All entries are integers, \(r^2e=1\), and the diagonal is one modulo three.
Hence \(r=e=1\), and \(t\in3\mathbb Z\), so \(u\in\langle b\rangle\).

It follows that \(\Phi\) detects every nonidentity word with reduced amalgam syllable length at most two, with arbitrary vertex elements as syllables.
For a mixed two-syllable word, failure of the identity twist makes its two underlying vertex elements inverses, and failure of the other two twists would put that element in the edge, contradicting reduction.
A three-syllable word is conjugate to a word of length at most two: move its first syllable to the end and multiply the two syllables in that vertex.
Thus \(\Phi\) also detects all nonidentity words of length at most three, and every conjugate of such a word.

This does not give a normal-form induction.
The nonidentity four-syllable word \([a_1,a_2]\) is killed by all three twists, as follows already from the [degree-one obstruction](../claims/Yin_C_A0376_v1.md#the-complete-fixed-degree-obstruction).
Correct vertex intersection and faithfulness on the vertices are therefore insufficient for faithfulness of the amalgam.
The next construction preserves an entire finite quotient normal form rather than just its two-syllable intersections.

<a id="finite-coset-quotients-give-a-candidate-for-the-whole-double"></a>
## The fixed finite-coset theorem

The complete argument is now fixed in [C377](../claims/Yin_C_A0377_v1.md#statement).
It gives relative-closedness separation, an explicit free-kernel model, equivariant embeddings into torsion-free analytic pro-three groups, and the complex regular-rank passage for the whole selected double.
Its current mathematical assessment and independent-review scope belong to that Claim.
The earlier twist probes above are different constructions and are not dependencies of the finite-coset proof.

## The compatible-amalgam extension

The complete different-vertex extension is accepted in [C377 v2](../claims/Yin_C_A0377_v2.md#decision-reviewed-compatible-amalgams), with [independent review](../audits/reviews/Yin_R_A0304_v2.md#compatible-amalgam-finding).
It enlarges the edge only in the generated overgroup and preserves every nonedge syllable of the two original vertices.
The fixed Claim owns the complete closure, injection and regular-rank argument.

A more elaborate finite-extension route was considered before this embedding comparison.
The standard Kaluzhnin--Krasner construction embeds a group extension in the complete wreath product of its kernel and quotient.
[Ols15, arXiv:1502.07052v1, Section 1, equations (1)--(2)](https://arxiv.org/html/1502.07052v1#S1) supplies the formula and its injectivity argument, inspected on printed/PDF pp. 1--2.
The arXiv record identifies the 2015 submission; the rendered PDF title page also prints 23 August 2021, so that header is not treated as a separate verified submission.
Only this introductory construction was inspected, not the later splitting and metabelian results or the original Kaluzhnin--Krasner paper.
The shorter inclusion into \(V*_K V\) makes that additional construction unnecessary for the present two-vertex extension.
The compatible-amalgam extension uses the shorter direct embedding.
The wreath construction becomes relevant again for the separate finite-graph candidate below, whose quotient extension need not split.

## One HNN edge implemented by an ambient conjugator

The complete one-HNN argument is accepted in [C377 v3](../claims/Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn), with [independent review](../audits/reviews/Yin_R_A0304_v3.md#compatible-hnn-finding).
It matches both Britton pinches under \(t\mapsto zp\), embeds the centralizer extension into a relatively closed double in \(P\times\mathbb Z_3\), and restricts the accepted rank theorem.
The specified ambient conjugator and both relative-closedness conditions remain hypotheses.
The proof of this fixed version does not assert a finite-graph theorem.

## Finite graphs through a free kernel and a wreath embedding

The next candidate concerns a finite connected graph of finitely generated vertex groups, with fundamental group \(\Gamma\), together with a specified homomorphism
\[
                            \phi:\Gamma\longrightarrow P,
\]
where \(P\) is one torsion-free compact three-adic analytic pro-three group.
Require that \(\phi\) be injective on each vertex group and that each incident edge image be relatively closed in its vertex image for the induced topology from \(P\).
The map \(\phi\) is permitted to have a kernel on mixed words.
Its existence supplies compatibility of all edge maps and stable letters at once, rather than asking whether separate vertex embeddings can be chosen compatibly.
The candidate conclusion is complex strong Atiyah for \(\Gamma\), still under these explicit common-ambient and edge hypotheses.

Here is the proposed complete construction and its current verification boundary.
Choose a decreasing cofinal normal sequence \(P_l\) as in C377 v1 and reduce the vertex images and edge images modulo \(P_l\).
Using the reductions of \(\phi\)'s stable-letter images should produce a quotient graph of finite groups \(\Gamma_l\), a map \(\gamma_l:\Gamma\to\Gamma_l\), and a compatible map
\[
 \pi_l:\Gamma_l\longrightarrow I_l\le P/P_l,
 \qquad \pi_l\gamma_l=q_l\phi,
\]
where \(I_l\) is the finite image.
The intended vertex restrictions of \(\pi_l\) are the actual subgroup inclusions into \(P/P_l\).
Relative closedness should preserve every nonedge label in a given finite reduced graph word at every sufficiently large level, so that \(\gamma_l\) eventually detects that word.

The first new interface to fix is this quotient graph with all edge-kernel identifications and reduced-word exclusions simultaneously checked.
The next is that
\[
                    F_l:=\ker\pi_l
\]
is free of finite rank: the expected proof uses its free action on the Bass--Serre tree, since it meets every conjugate of a vertex group trivially, followed by finite index and finite generation.
These are established Bass--Serre mechanisms, but their exact source passages and this application have not yet been fixed here.
No finite \(\Gamma_l\) or torsion-free \(\Gamma_l\) is asserted.

If these interfaces hold, put \(P'_l=q_l^{-1}(I_l)\), and use the pullback
\[
 \widehat\Gamma_l
    =\{(g,p)\in\Gamma_l\times P'_l:\pi_l(g)=q_l(p)\}.
\]
It receives the whole-group map \(x\mapsto(\gamma_l(x),\phi(x))\).
A normalized transversal for \(\Gamma_l\to I_l\) gives the standard Kaluzhnin--Krasner embedding
\[
                    \Gamma_l\hookrightarrow F_l^{I_l}\rtimes I_l
\]
over the same quotient \(I_l\), without assuming the extension splits.
Pulling it back gives
\(\widehat\Gamma_l\hookrightarrow F_l^{I_l}\rtimes P'_l\).
Embedding the finite-rank free \(F_l\) in \(K=I+3M_2(\mathbb Z_3)\) componentwise then gives
\[
                  \widehat\Gamma_l\hookrightarrow K^{I_l}\rtimes P'_l.
\]
The action here is the finite coordinate permutation from the wreath embedding.
Its exact left/right convention and pullback formula still need to be written and checked together; the inspected Ols15 formula above supplies the standard source input.

The last group should satisfy the same compact analytic pro-three and torsion-free checks as C377 v1: \(P'_l\) is an open subgroup of \(P\), the coordinate action has finite image, and a finite-order element first projects trivially to \(P'_l\), then is trivial in the \(K\) coordinates.
Tail separation would then give the already established complex marked-rank argument.
This does not require the intermediate amalgams to embed faithfully in one fixed analytic group.
It is a new candidate beyond the accepted double and compatible-amalgam results, not an accepted finite-graph conclusion.
The next investigation is to fix the two indicated graph interfaces and the actual wreath/pullback conventions before any new theorem is adopted.

## Failure of the three-adic coset construction without relative closedness

Take the additive ambient group \(P=\mathbb Z_3\), the subgroup \(V=\mathbb Z\), and \(H=2\mathbb Z\).
Multiplication by two is a homeomorphism of \(\mathbb Z_3\), so \(\overline H^{\,P}=P\) and \(V\cap\overline H^{\,P}=V\ne H\).
For every finite three-power quotient, the image of \(H\) is the entire quotient, so the coset set \(Q_l/H_l\) is a singleton.
The free factor in C377 v1's construction is then trivial and all its maps reduce to the fold into \(P\).
They kill the nonidentity amalgam word \(xy^{-1}\) in
\[
                          V*_H V=\langle x,y\mid x^2=y^2\rangle.
\]
It is nonidentity by reduced normal form, since neither \(1\) nor \(-1\) in the additive vertex belongs to \(2\mathbb Z\).

This is not a counterexample to strong Atiyah.
Put \(u=xy^{-1}\), \(t=y\), so \(x=ut\).
The defining relation becomes \(tut^{-1}=u^{-1}\), giving the Klein-bottle group \(\mathbb Z\rtimes_{-1}\mathbb Z\).
Its explicit pair model is torsion-free: a finite-order pair projects to zero in the second \(\mathbb Z\), after which its first coordinate also vanishes.
The subgroup generated by \(u,t^2\) is free abelian of rank two and has index two.
This torsion-free elementary-amenable group is among the [known positive classes](../ledger/Yin_L_A0001_v1.md#known-positive-results).
The failed conclusion is the universal separation of this particular three-adic coset construction after omitting its closedness assumption.
Changing the prime or using a different construction is a different mechanism; the example does not make relative closedness a necessary condition for strong Atiyah.

## A related linearity theorem and its present scope

The primary [DT26 arXiv v2](https://arxiv.org/html/2603.23969v2), Theorems 1.1, 1.5 and 2.1, was inspected at statement scope.
The first uses noncocompactness in the edge's Zariski closure for a nonlinearity conclusion; the second requires adjoint trace field different from \(\mathbb Q\).
The matrix-entry criterion requires a common fixed identity block whose entries detect subgroup membership.
The source proofs were not audited in this comparison.

For \(V=\Gamma(3)\), the adjoint matrices are rational, so its adjoint trace field is \(\mathbb Q\).
The real Zariski closure of \(\langle b\rangle\) is \(\{I+tE_{12}:t\in\mathbb R\}\); the edge is its lattice \(3\mathbb Z\), with compact quotient.
Thus the specified negative theorem and trace-field positive theorem do not decide this double.
No required identity-block membership detector has been constructed here.
This does not exclude other source mechanisms or the larger full-centralizer family.

## Inspection limits

The scoped comparison on 2026-12-02 reused JZ19, Rei06 and C370, read the published LL18 passages listed above, and checked SP25 v2, Theorem 2.17 and Conjecture 7.1, in the retained original.
The complex marked-rank corollary was read directly in the retained JZ19 journal edition.
The later formal-series attribution check inspected AD07, Theorem 2.11 and historical remarks 2.12, in the author's 31 March 2006 version on PDF p. 6.
It confirms the classical Magnus--Fox embedding and identifies Mag35, Satz I, as the group-embedding source.
The original Mag35 proof was not read; its digitized title and article identity and the precise attribution in AD07 were sufficient for the present reference use.
AD07 and Mag35 were added to the shared bibliography.
The particular alternating coefficient and all required local representation formulas are proved directly in C376, rather than adopted from an unchecked original proof.
The finite native search and exact witness checks are retained in J13 with their actual scope and self-check relationship.
C376 is independently accepted at its exact scope.
The finite-coset theorem is independently accepted as C377; no full-double conclusion is inferred from C376's diagonal family.
The standard two-domain ping-pong source statement was checked at Mor15, Exercise 4.9#4, printed p. 76 / PDF p. 92; its parameter-three application is proved directly in C377.
