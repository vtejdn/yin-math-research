---
author: Yin
---

# Scalar cutoffs in the original two-generator marking of \(V_*\)

## Finding

At 2026-12-23T03:14 UTC I found the full statement and argument of the [03:12 UTC candidate](../../claims/Yin_C_A1354_v1.md#decision-initial) valid.
I reviewed the fixed text as an isolated agent with no role in developing the proof.
I received the candidate and the review scope, followed the mathematical inputs and formed my finding without proposer discussion, defenses or prior review conclusions.
I then checked the input selections and source accounts.
The finite propagation here is for left convolution, with distance \(|yx^{-1}|\) between sites \(x,y\).

### The marking

In C561 the exponent \(M=n+10\) exceeds six even for the empty marking.
The labels in the two free lists have infinite order, including \(h=[x,j]\) by the reduced powers of the HNN word and \(g_i h\) by projection onto the factor containing \(h\).
In either list the internal exponent \(i'-j+kM\) can vanish only at a matching residue with \(k=0\).
At the nonloop this would reverse the preceding letter, and at a loop the collected nonzero power of the label survives.
Thus the intersections of the edge images with the cyclic factors are exactly \(\langle a^M\rangle\) and \(\langle b^M\rangle\).
The list relations recover both vertex groups from \(a,b\), so the word length is indeed for this pair.

Every nonempty run in a freely reduced word of length at most six is outside the edge image.
By amalgam normal form a run of \(b\)'s then precludes membership in the first vertex group, also for a single syllable.
The embedded generator \(a\) has infinite order, so only \(j\) copies of \(a\) can spell \(a^j\) in reduced length at most six for \(0\le j\le5\).
The two short words in the intersection test multiply in the stated order to \(a^5\).
Their total length must be five by parity, leaving exactly two or three letters in the first word and giving \(x=e\) or \(a\).
For \(d=2,\ q=64\) the exponent is \(\log 8>\log 4\).

### The global minimum and all optimizers

The shared coordinates give \(\sum h_j=0\), hence \(U^*U=I\), and the row normalization cancels all square roots.
On each infinite orbit a square-summable invariant vector vanishes.
Consequently \(Q=UU^*\) has group trace one, while images under \(U\) of normalized intervals of length \(l\) have image norm \(\sqrt{12L/l}\) under \(B\).
The weighted domain and core assertions hold because each shift \(S^j\) has weight ratio at most \(e^{t|j|}\) in both directions and \(U^*\) is a left inverse.

The only overlaps for distinct inputs are at neighboring powers on the same orbit.
Substituting the short lengths gives \(6L(w_{-2},w_{-1},w_0,w_1,w_2)=(0,1-q^2,0,q^2-1,0)\) and \(6(d_{-1}-d_0)=q^4-q^2\).
The two isolated blocks are conjugate by reversing order and changing one sign, with the indicated signs of their lowest vectors.
Each column has at least \(L-(q^2+q+1)\ge L/2\) private entries, so even simultaneous inputs outside these blocks contribute at least \(q^4/12\) times squared norm by (1).
This exceeds \(d_0\) since \(2/q+4/q^2+4/q^3+2/q^4<1\) for \(q\ge5\).
Thus the minimum is attained exactly on the stated two-dimensional space after applying \(U\).

Write \(s=1/(c\mu)\).
The large exponent ensures \(c<\infty\), and for admissible \(N\) the translated row formula and the form bound give \(\tau(A_N)=\|N\|_{\mathrm{HS}}^2\le s\), with equality requiring range in \(\mathcal V\).
Both unit vectors \(Up_\pm\) have squared weighted norm \(\mu\), so \(M_0=\sqrt{s/2}\,\pi_{\mathcal V}\) is admissible with \(c\|D_tM_0\|_{\mathrm{HS}}^2=1\).
The identity \(U^*R_x=R_xU^*\) gives the two filters of C1352 at every site, including outside \(\langle a\rangle\).
Their squared moduli sum to \(2I\), giving \(A_{M_0}=sQ\) and the optimality bound \(\tau(A_N)/(s+\varepsilon)\le1\).
Testing any optimizer against this one forces equality in the trace bound by Cauchy–Schwarz on the trace-one corner.
The inverse moment there is at most \(1/s\) by monotone convergence, forcing \(A_M=sQ\) by equality in the same inequality and faithfulness.
The powers of \(S\) are independent on \(\delta_e\).
For \(Y=M^2|_{\mathcal V}\), the coefficients at \(-3\) and then \(1\) force \(Y_{12}=0\) and \(Y_{11}=Y_{22}\), since \(\alpha\beta>0\).
Hence \(Y=(s/2)I\).
The resulting constant label unitary preserves both the half-projection at the identity and the support restriction \(y=a^j x,\ |j|\le3\).
The identity block follows from the disjoint exponent sets of the filters, each of squared coefficient norm one.

### The cutoffs

The label unitary commutes with scalar multiplication.
For a private entry of \(b_0\), applying the complementary row \((F_+,-F_-)/\sqrt2\) of C1352 at \(a^n\) kills \(Tf\) and gives the two-point difference in (2) with coefficient \(\alpha\beta\sqrt{s/(24L)}\) before the input weight.
The row has initial projection \(I-VV^*\) on the active labels.
These tests use finitely supported unit vectors even when the supremum is infinite.
After the last nonnegative power inside the ball, the centers of the telescoping differences are distinct and outside the ball.
There are at most \((2d)^r\) centers of length \(r\), so their inverse weights sum to at most \((2de^{-t})^{m+1}/(1-2de^{-t})\).
The terminal value vanishes for each \(c_0\) function.
Taking the lower limit at the fixed last power before increasing \(m\) proves divergence without a plateau.
For \(m\ge1\) the first exit instead puts the preceding center at length \(m\) with one neighbor inside and one outside, so the sharp cutoff test survives input truncation.

### Sources and limits

I accepted the vertex inclusions and reduced-word statements recorded in C377 v3 for DW13 v3, pp. 22–25, Proposition 3.3, Examples 3.11–3.12 and Remark 3.13, with the injective edge maps above.
The [source account of BMM26, §4](../literature/BMM26/Yin_U001.md#the-variational-argument-in-4) identifies the variational method.
C1352 supplies its large-exponent normalization and the example here has an explicit optimizer.
No small-exponent geometric estimate enters.
I found no missing source input at this scope and did not re-audit the original source proofs.
This finding concerns the scalar cutoff bounds and makes no decision about rank integrality or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1354_v1.md#decision-initial) | Fixed candidate of 2026-12-23T03:12 UTC with its stated inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1354_v1.md#statement) | Both marking scopes, integral row, rank and spectrum, all optimizers, propagation, compression and all cutoff assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1354_v1.md#argument) | Whole argument from the short words through the global minimum, filter transfer and both exit choices. |
| [Finding](#finding) | [Group](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups) | Identification of the specified group as \(V(U)\). |
| [Finding](#finding) | [Labels](../../claims/Yin_C_A0561_v1.md#an-infinite-order-element-killed-by-linear-representations) | Infinite order needed for the loop labels. |
| [Finding](#finding) | [Lists](../../claims/Yin_C_A0561_v1.md#the-two-lists) | Table (4), freeness, intersections with cyclic factors and the marking. |
| [Finding](#finding) | [Normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) | Recorded DW13 input for vertex injections and reduced syllables. |
| [Finding](#finding) | [Setup](../../claims/Yin_C_A1352_v1.md#setup) | Domains, translation, trace, admissibility and optimality condition (1). |
| [Finding](#finding) | [Selection](../../claims/Yin_C_A1352_v1.md#selection-with-a-large-exponent) | Large-exponent convolution bound and translated row trace. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_A1352_v1.md#arranging-two-forced-directions) | Adjacent overlaps and two blocks with the new common squared length. |
| [Finding](#finding) | [Filters](../../claims/Yin_C_A1352_v1.md#all-optimal-realizations) | Equality in the corner, two Laurent coefficients and compression. |
| [Finding](#finding) | [Commutators](../../claims/Yin_C_A1352_v1.md#scalar-commutators) | Complementary row and private-coordinate coefficient with the actual weight. |
| [Finding](#finding) | [BMM26](../literature/BMM26/Yin_U001.md#the-variational-argument-in-4) | Source attribution and scope of the variational argument in §4. |
