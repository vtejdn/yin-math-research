---
author: Yin
---

# Independent review of the compatible HNN extension

## Review arrangement and inputs

This review was performed for Yin at 2026-12-02T07:34 UTC by a reviewing agent outside the substantive development of C377 v3.
The reviewer had previously reviewed the fixed v1 and v2 materials independently, but had not developed or repaired the HNN proof.
Those earlier fixed materials and review records were present in the context; v2 is context only and supplies no premise or reused coverage for this finding.
The new proof input was the frozen [Yin_C_A0377_v3](../../claims/Yin_C_A0377_v3.md), together with its actual v1 dependency, the normal-form source and the original Task contract.
No HNN exploration draft, development dialogue, strategy discussion, other new draft or prior verdict about v3 was supplied or consulted.
No substantive repair was supplied.

The entire v3 Statement, Argument, Normal-form source and stated limitations were checked.
The unchanged theorem in [C377 v1](../../claims/Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) is reused with [its existing independent review](Yin_R_A0304_v1.md#whole-proof-finding), only at that review's actual scope and external-proof limits.
Every new hypothesis substitution and every inference from that theorem in v3 was independently checked here.
The [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) was read to preserve its original all-torsion-free-group quantifier and unnormalized left-convolution trace.

The normal-form original is [DW13, arXiv:1307.8297v3](../../literature/pdf/DW13--arxiv-v3.pdf#page=20), the identified v3 of 16 March 2022.
The current review rechecked the oriented edge conventions on p. 21, Examples 3.11–3.12 and the displayed Britton rules on p. 24, and Remark 3.13 on p. 25; pp. 24–25 were inspected visually.
The prior direct reading of Definition 3.1 on p. 20, Proposition 3.3 on p. 22 and Proposition 3.7 with Corollaries 3.8–3.9 on p. 23 remains applicable to the unchanged source and is reused for the general normal-form and vertex-injection interface.
This is a scoped use of the established normal-form theorem, not a whole-article audit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Compatible-HNN finding](#compatible-hnn-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Compatible-HNN finding](#compatible-hnn-finding) | [Exact v3 statement](../../claims/Yin_C_A0377_v3.md#statement) | Both relative-closedness assumptions, the specified ambient conjugator, the complete HNN embedding, torsion-freeness, arbitrary finite complex matrices and all separating-image conclusions. |
| [Compatible-HNN finding](#compatible-hnn-finding) | [Complete v3 argument](../../claims/Yin_C_A0377_v3.md#argument) | Closure and conjugation identities, both Britton orientations, the centralizer presentation, its amalgam embedding, every v1 hypothesis and the full rank-inheritance chain. |
| [Compatible-HNN finding](#compatible-hnn-finding) | [Normal-form source](../../claims/Yin_C_A0377_v3.md#normal-form-source) | DW13 v3 amalgam and HNN normal forms, exact edge orientation and absence of finite-generation or algorithmic hypotheses in the invoked assertions, with the recorded source depth. |
| [Compatible-HNN finding](#compatible-hnn-finding) | [Extension boundary](../../claims/Yin_C_A0377_v3.md#what-this-does-and-does-not-extend) | One compatible HNN edge, arbitrary finite normal-form length and the explicit exclusion of an unproved general finite-graph extension. |
| [Compatible-HNN finding](#compatible-hnn-finding) | [Accepted v1 dependency](../../claims/Yin_C_A0377_v1.md#decision-reviewed-analytic-doubles) | Actual selected dependency, applied directly to W and L in the enlarged analytic ambient group; v2 and Kaluzhnin–Krasner are not premises. |
| [Compatible-HNN finding](#compatible-hnn-finding) | [Exact v1 theorem](../../claims/Yin_C_A0377_v1.md#statement) | The finite-generation and relative-closedness hypotheses, torsion-free analytic image groups, tail separation and eventual rank equality for every fixed complex matrix. |
| [Compatible-HNN finding](#compatible-hnn-finding) | [Existing independent v1 finding](Yin_R_A0304_v1.md#whole-proof-finding) | Reuse of the unchanged complete v1 proof and its accepted JZ19 inputs at their recorded scope; no retrospective extension of that finding to the new HNN proof. |
| [Compatible-HNN finding](#compatible-hnn-finding) | [Original contract](../../tasks/Yin_T_A0001_v1.md#contract) | Preservation of all original quantifiers and trace normalization; the present group class does not complete the original Task. |

<a id="compatible-hnn-finding"></a>
## Finding: the stated compatible HNN theorem is proved

No unresolved mathematical gap was found in the complete v3 proof, relative to the unchanged accepted v1 theorem and the established normal-form input at their checked scopes.
Every conclusion of the Statement follows, including the actual injective map into a covered double and eventual equality of the restricted image ranks.
The following checks give the grounds for this conclusion.

### Closure and the two associated subgroups

Adding the specified element \(p\) to a finite generating set of \(A\) makes \(V=\langle A,p\rangle\) finitely generated inside the given \(P\).
The group \(C=\overline{H_0}^{\,P}\) is closed, and \(H_0\le K=V\cap C\le C\), so \(\overline K^{\,P}=C\) and \(V\cap\overline K^{\,P}=K\).
The first relative-closedness assumption gives \(A\cap K=H_0\).

Because \(p\in V\), conjugation by \(p\) preserves \(V\).
Because conjugation is a homeomorphism of \(P\), it carries \(C\) to the closure of \(p^{-1}H_0p=H_1\).
Thus
\[
 p^{-1}Kp
 =p^{-1}(V\cap C)p
 =V\cap p^{-1}Cp
 =V\cap\overline{H_1}^{\,P},
\]
and the second relative-closedness assumption gives \(A\cap p^{-1}Kp=H_1\).
Both asserted intersections (H3) therefore hold in the actual common ambient group.
There is no normality assumption on \(K\), and neither \(H_i\) nor \(K\) needs to be finitely generated.

### The HNN homomorphism and every stable-letter pattern

In the centralizer extension \(E\), the stable letter \(z\) commutes with every \(k\in K\).
Since \(H_0\le K\), substitution of \(t=zp\) sends every defining relation of \(\Gamma\) to
\[
 p^{-1}z^{-1}hzp=p^{-1}hp=\theta(h).
\]
This verifies the homomorphism, with the stated order of \(z\) and \(p\).

For injectivity, take an original Britton-reduced expression with coefficients in \(A\) and stable letters expanded as individual signs \(\varepsilon_i\in\{+1,-1\}\).
Substitution sends a positive letter to \(zp\) and a negative letter to \(p^{-1}z^{-1}\).
After multiplication of adjacent base coefficients, the coefficient between consecutive \(z\)-letters is as follows, where \(a\) is the corresponding original coefficient.

| Consecutive signs | Collected coefficient in V | Possible pinch in E |
| --- | --- | --- |
| \((-1,+1)\) | \(a\) | Exactly when \(a\in K\), equivalently \(a\in H_0\). |
| \((+1,-1)\) | \(pap^{-1}\) | Exactly when \(a\in p^{-1}Kp\), equivalently \(a\in H_1\). |
| \((+1,+1)\) | \(pa\) | None: the stable-letter signs are equal. |
| \((-1,-1)\) | \(ap^{-1}\) | None: the stable-letter signs are equal. |

The two opposite-sign cases are exactly the original forbidden pinches \(t^{-1}at\) with \(a\in H_0\), and \(tat^{-1}\) with \(a\in H_1\).
The endpoint coefficients introduce no additional pair of stable letters.
Identity coefficients between equal signs leave equal signs and cause no cancellation.
Consequently the substituted word remains Britton-reduced with a nonempty stable-letter sequence, and the normal-form theorem makes it nonidentity in \(E\).
At stable-letter length zero, the source vertex injection identifies the nonidentity element with its nonidentity image in \(A\le V\le E\).
This checks arbitrary finite words, including both orientations and all base coefficients, and proves \(\Gamma\hookrightarrow E\).

The source convention is \(\bar y a y=a^y\) for \(a\in G_y\).
For the original extension, \(G_y=H_0\), \(G_{\bar y}=H_1\), \(a^y=\theta(a)\) and \(y=t\); reversing the oriented edge gives the inverse relation on \(H_1\).
For \(E\), both edge subgroups are \(K\) and the edge isomorphism is the identity.
Example 3.12 and the displayed rules therefore match exactly the two orientations above.
Remark 3.13 preserves the edge sequence in the convergent normal form, providing the required nontriviality assertion.
No decidable-membership or other hypothesis from the later word-problem corollary is used.

### The centralizer presentation and its embedding into the double

The isomorphism (H5) follows from the actual presentations.
The map \(K\times\mathbb Z\to E\), \((k,n)\mapsto kz^n\), is a homomorphism because \(z\) centralizes \(K\), and it agrees on \(K\) with the map from \(V\).
Conversely, in \(V*_K(K\times\mathbb Z)\) the element \((e,1)\) in the second vertex commutes with the common edge \(K\), so it supplies the stable generator for a map from \(E\).
The two resulting homomorphisms fix \(V\) and \(z\), which generate the groups, and are inverse.
Thus (H5) introduces no unproved injectivity or additional relation.

The product \(\widetilde P=P\times(\mathbb Z_3,+)\) is torsion-free, compact, three-adic analytic and pro-three.
These properties are preserved by this finite direct product; the additive factor is a one-dimensional compact analytic pro-three group with no nonzero torsion.
The faithful inclusion \(\mathbb Z\hookrightarrow\mathbb Z_3\) realizes \(W=V\times\mathbb Z\) as an abstract subgroup of \(\widetilde P\).
A finite generating set of \(V\), together with the integer generator, generates \(W\).

For \(L=K\times\{0\}\), the second factor remains the closed singleton \(\{0\}\) under closure, so
\[
 \overline L^{\,\widetilde P}=C\times\{0\},
 \qquad W\cap\overline L^{\,\widetilde P}=K\times\{0\}=L.
\]
These are exactly the finite-generation and relative-closedness hypotheses needed to apply v1 to \(D=W*_L W\).

The first vertex of (H5) injects as \(V\times\{0\}\) in the first copy of \(W\), and the second injects as \(K\times\mathbb Z\) in the second copy.
They agree on the edge after amalgamating \(L\).
Their intersections with \(L\) are exactly \(K\times\{0\}\).
A first-vertex nonedge syllable has its \(V\)-coordinate outside \(K\); a second-vertex nonedge syllable has nonzero integer coordinate.
Both therefore remain outside \(L\), so every positive-length amalgam-reduced word remains reduced in \(D\).
Nonidentity edge elements remain nonidentity in a target vertex.
The amalgam normal form therefore proves \(E\hookrightarrow D\), completing (H7).
The use of DW13 Example 3.11, Proposition 3.3, the vertex injections and the based-loop/spanning-tree identification is exactly the same normal-form interface, without using the mathematical conclusion of C377 v2.
Only the covering vertices \(W\) must be finitely generated; the possible infinite generation of \(K\times\mathbb Z\) causes no missing hypothesis.

### Torsion, unnormalized trace and image ranks

The v1 theorem makes \(D\) torsion-free, and the verified injection makes \(\Gamma\) torsion-free.
Identify \(\Gamma\) with its image in \(D\).
For every finite matrix \(M\) over \(\mathbb C\Gamma\), left convolution preserves each right coset \(\Gamma d\), and translation of the basis identifies every such block with the regular operator over \(\Gamma\).
The orthogonal kernel projection has the same block decomposition.
The canonical trace is evaluated on the identity vectors in the identity coset, so both kernel dimension and regular rank agree over \(\Gamma\) and \(D\).
The sum of the \(n\) diagonal traces remains unnormalized, and the kernel dimension is \(n-\operatorname{rk}_\Gamma(M)\).
Integrality in \(D\) therefore proves the full matrix assertion in \(\Gamma\).

Let \(\eta_l:D\to E_l\) be the actual sequence supplied by v1.
Injectivity of (H7) turns every nonidentity element of \(\Gamma\) into a nonidentity element of \(D\), so restriction gives detection at every sufficiently large level.
The image subgroup is contained in \(\eta_l(D)\), which has complex strong Atiyah.
The same subgroup rank equality therefore gives complex strong Atiyah for the restricted image.
It is also a subgroup of the profinite \(E_l\), whose finite quotients separate its elements, proving residual finiteness and hence soficity.

For the fixed matrix \(M\), its image matrix has equal regular ranks over the restricted image subgroup and over \(\eta_l(D)\), again by the coset decomposition.
Combining this levelwise equality with the rank equality over \(\Gamma\) and \(D\), and with the eventual equality in v1, proves the claimed eventual integer-rank equality for the same restricted sequence.
No individual \(\eta_l\) is assumed injective, and no new uniform threshold over all matrices is asserted.
Arbitrary complex coefficients are retained throughout; there is no replacement by algebraic coefficients or by ranks of three-adic matrix representations.

### Boundary cases and the exact theorem scope

The argument includes trivial associated subgroups, trivial base groups, \(p=e\), and the case in which an associated subgroup equals \(A\), whenever the displayed hypotheses hold.
If the centralizer edge equals \(V\), the construction still has the prescribed presentation and embeds in the covered double.
The proof uses both intersections in (H3), one for each orientation, and implements the entire edge isomorphism by the specified conjugator.
It does not replace that hypothesis by an unspecified isomorphism or by partial agreement on a generating sample.

The conclusion covers one compatible HNN edge with arbitrary finite normal-form length and all finite complex matrices.
It supplies no claim for general finite graphs of groups: the existence of the separating image sequence does not give one injective analytic ambient realization with the relative-closedness data needed for another step.
The limitation paragraph therefore correctly identifies what the proof has and has not established.
There is no invocation of Kaluzhnin–Krasner, no universal-localization or exact Tor conclusion, and no completion of the original A0001 contract.

## Reuse and external-proof boundary

The unchanged v1 theorem and its JZ19 Corollaries 1.2(4) and 1.4 inputs are reused through [R304 v1](Yin_R_A0304_v1.md#whole-proof-finding), retaining its source qualifications and proof-inspection limits.
The current finding independently covers the new HNN argument and all dependency substitutions; it does not claim another complete audit of JZ19 or FL06, and it does not transfer v2 review coverage to v3.
DW13 is accepted at the exact established normal-form scope recorded above, with its oriented relations and local application checked directly.
No structural check, numerical computation or formal proof-assistant run supplies the mathematical verdict.
