---
author: Yin
---

# Independent review of measurable cuts and Hilbert space displacements

## Finding

At 2026-12-27T14:55 UTC I found that the [argument of C2094 v1](../../claims/Yin_C_A2094_v1.md#argument) establishes the [whole statement](../../claims/Yin_C_A2094_v1.md#statement) of the [initial decision](../../claims/Yin_C_A2094_v1.md#decision-initial) dated 2026-12-27T14:52 UTC, unfiltered Git blob `0d06ef1191648a27f59162cd7f87bb0ef94c52fe`.
The little-oh conclusion (4) concerns actions on the whole support group.
On the subgroups the conclusions are (3) and the necessary cost (12).
Existence at unbounded length and the torsion-free determinant questions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) remain open here.

I reviewed this proposal for Yin as an isolated agent with no role in developing or repairing the proof.
I received the fixed input and scope without the proposer's discussion, defenses or prior verdicts on C2094.
I formed my findings from the proposal, contract and necessary mathematical inputs before checking the selected decisions and review coverage of the direct dependencies.

### Inputs and compressed dimensions

The two sign-related kernels in C2074 have equal dimension and form a direct sum on the kernel of \(C_i\), which equals \(\ker A_{i+1}\) by the positive lower bound on \(D_i\).
Iteration and the finite trace \(k\) give injectivity, and polar decomposition gives dense range also for the adjoint argument.
Thus \(A_{i+1}^*(D_i-E_U D_i)A_{i+1}=0\) implies \(D_i=E_U D_i\), as required to use the products on \(U\).
The uniform positive mass at one fixed depth on all tails in C2074 and its lower iteration give \(c/t\), with the trace summed on matrix coordinates.
The identity coset term in the Gram decomposition of C2075 is \((I-X_i)^*(I-X_i)\), bounded by \(B_i\le MP_i\).
If \(F_i\) were empty, \(B_i\ge I\) would contradict the mass bound.
Oddness places \(F_i\) outside \(H_{i+1}\), and the coefficient bound gives \(|F_i|\le2K\), \(|S_i|\le(1+K)^2\).

Covariance gives \(Z_y(g,e)=Z_{gy}(e,g^{-1})\).
Integrating squared Hilbert–Schmidt norms and summing gives equal traces for the two supports when applied to the polar partial isometry.
The projection of \(V\) off \(W\) has kernel \(V\cap W\) and range dense in \(\overline{V+W}\ominus W\).
Consequently an injective field preserves dimensions of finite trace spaces, their closed sum and hence their intersection after closing the images.
Countability allows simultaneous almost everywhere identities, and these trace calculations require no freeness or finite total measure.

Zero extension to \(U\) computes the compressed form exactly because both column labels lie in \(J\).
Diagonal signs on right cosets of \(J\cap U_i\) preserve \(P_E\) and the identity diagonal of the conjugate projections.
Writing \(D=\log(2L^2/a)\), the two identities for \(u,u'\) give
\[
 (1-e^{-s})(\|u\|+\|u'\|)\le L\|u+u'\|.
\]
Thus the sum is closed and direct, and the two product orders give \(\|C_i(u+u')\|\le2L^2 e^{-s}\|u+u'\|\).
Projection onto the next low space is injective by the strict inequality on its orthogonal complement.
After \(r\) steps from \(s=C2^{l-j}\) the parameter is \((s+D)2^{-r}-D\ge\log(2\sqrt M)\) for \(r\le l-j\).
On \(E\setminus Z_l(E)\) the missing connections give \(\|(I-X_l)v\|\ge\|v\|\), excluding every nonzero vector of that last low space supported there.
Its dimension is at most \(k\nu(Z_l(E))\), proving (5).

### The cut and the Gaussian action

The threshold \(e^{-2s}/\sqrt M\) for \(|A_j|\) gives the required lower dimension through \(e^{-4s}\) for \(B_j\) by form order and the subgroup trace law.
The commutator term at \(g\) has output supported on \(gE\triangle E\).
On the remaining kernel inside \(p\), the component after cutting above the compressed threshold \(e^{-2s}\) has norm at most \(e^{-2s}\) times the original norm.
Its trace cost is at most \(k\nu(E)e^{-4s}\) by the finite output projection.
The discarded input costs at most the commutator rank even for infinite trace \(p\).
For \(h=l-j\), the coefficient available on the left of (2) is at least
\[
 \frac{c2^h}{k(2C2^h+\tfrac12\log M)}-2^h e^{-4C2^h}
 \longrightarrow \frac{c}{2kC}>0 .
\]
This gives a common \(m_0\) and \(c_0\).

The cocycle identity preserves the closed span of the displacement vectors under every orthogonal part.
It gives equal covariances of the centered Gaussian increments and the original process, hence equal laws on the countable coordinates.
On \(\omega(e)=0\), composing the two translations in (6) adds \(\omega(h)+\omega(gh)-\omega(h)=\omega(gh)\).
Translation in the real variable and invariance of the first marginal give measure preservation.
For \(\delta=\min_{g\in F_l}\|b(g)\|>0\), take \(n=\beta\delta\) with \(0<8K\beta\le c_0/2\).
The density bound in (7) absorbs the overlap term and \(\mathbb E|\omega(s)|\le\|b(s)\|\) bounds the remaining sum, proving (3).
The case \(\delta=0\) is automatic.

### Additivity and the two ends

For each fixed label the square of the sum of the caps along one word bounds its second moment uniformly over the sequence.
The expected excess beyond \(r>0\) is at most that bound divided by \(r\).
Outside the enlarged interval the translated interval has length at most the excess, giving (8).
Equal dimensions of \(Y_m(B)\) and \(E_m\) give \(d(E_m,Y_m(B))=d(Y_m(B),E_m)\), so (8) at zero bounds the iterated limit.
The extraction involves only countably many bounded sequences, with translation invariance for both ends.

In the reverse inequality for (9) the exact overcount is
\[
 d(W,Y)+d(W\cap Y,Z)-d(W,Z)=d(W\cap Z,Y)
 \le d(Z,Y)=d(Y_m(D),E_{m+s}).
\]
Here \(D\) denotes the second matrix in (9).
Intersecting \(Y_p(B)\subset Y\) with \(W\) loses at most \(\epsilon_B(r)\), while the displayed term is at most \(\epsilon_D(s)\).
The upper inequality follows by inserting \(Y_p(B)\) and using preservation of intersection dimensions under \(B\).
Taking brackets, then \(m,p,n\) in order, and finally removing both errors gives equality.
The diagonal sign intertwines the closed images and preserves intersection traces for the adjoints as well.
Additivity on both products therefore gives (10), with a finite common bound for all \(j\) on this subsequence.

The two radius-\(m\) correction intervals are disjoint, contained in \(E_n\) and disjoint from the retained interior.
Outside the radius-\(r\) intervals the two shifted endpoints cost length at most \(2(|\omega(g)|-r)_+\) in distribution.
The two interior residuals each cost at most \(d_{r,m}(B)\) by translation invariance.
On their common kernel with the exterior residual, \(Bw\to[B,P]v\) suffices since \(P^\circ(Pv-w)=P^\circ v\).
The strict upper space of the compressed \(B^*B\) bounds the distance to the low space by \(e^s\|B(Pv-w)\|\).
After interior projection the limiting distance to the closed projected low space is at most \(e^{-s}\|v\|\).
Taking the trace on that image and its orthogonal complement gives the last two terms of (11), without requiring bounded correcting vectors.

For \(n=\lfloor\alpha 2^l\rfloor\) the overlap estimate gives \(k2^{j-l}(2n)(2K)(4n)/(\eta2^l)\le16kK\alpha^2 2^j/\eta\).
At fixed \(j,r,m\) the lower bound \(c/(2s)\) in (11) gives a lower limit of at least \(c\alpha2^j/C\) on the left.
Sending \(m\) and then \(r\) to infinity leaves \(2w(A_j)\) besides the overlap.
Choosing \(\alpha>0\) small before increasing \(j\) contradicts (10).
If the minimum of the suprema failed the same decay, choosing witnesses at half the lower bound and taking their scaled direct sum loses at most another factor \(\sqrt{2K}\) while preserving every cap.
This proves the common choice in (4), including zero caps.
Word lengths in a fixed finitely generated overgroup give simultaneous pointwise control after dividing each cocycle by the maximum of one and its generator bound.

For (12), restriction to \(H_0\) gives \(E_{H_0}P_j\le(1+K)Y_j/a_j\).
Hence the compressed \(Y_j\) space through \(e^{-2s'}\) has dimension at most \(N_j(E_n,s)\), and the corrected norm error is at most \(e^{2s'}e^{-4s'}=e^{-2s'}\) per unit input.
The upper comparison with \(b_jMP_j\) supplies the lower spectral mass with the stated shifted denominator.
Both shifts are fixed as \(l\) tends to infinity for each \(j\).
In particular \(16kK\alpha/\eta\le c/(2C)\) permits \(c_\eta=c\alpha/(4C)\) independently of both comparison constants.
This argument uses no product identity over \(H_0\).
For an integer height \(h\) carrying the signs, surjectivity makes \(h(H_i)\) nonzero and the sign kernel maps to \(2h(H_i)\).
Thus \(h(H_{i+1})\subseteq 2h(H_i)\), and every label of \(F_i\) has nonzero height.
Excluding such heights on \(H_0\) in general would require a further estimate as indicated in the remaining question.

### The support example and sources

C561 supplies the two finitely presented torsion-free groups without finite quotients and the embedded free group in each copy of \(P\).
C1222 with a unit interval indicator gives a negative logarithm at some finite scale on \(V_*\).
The product and free product preserve the required absence of finite quotients.
Finite generation then forces trivial abelianization and every nilpotent image is trivial.
A directed cycle of allowed windows gives periodic generator permutations descending modulo any multiple of the period.
A multiple exceeding the displacement bound detects every nonzero displacement.
A repeated edge lies on a cycle, so only finitely many positions can carry nonzero displacements, also impossible by absence of finite quotients.

The coset vector is fixed by \(z\) and moved orthogonally by \(x\) since \(x\notin\langle xy\rangle\) by free reduction.
The two factor cocycles give \(b(z)=V_xv-v\), and pairing the cocycle identity on powers with \(v\) gives \(-n\) for every signed exponent \(n\).
Thus (4) excludes (13) even along a subsequence.
For the support construction each cyclic generator subgroup can meet at most one of the three free cyclic subgroups nontrivially, since powers in one cyclic subgroup commute.
An intervening power of \(r_i\) therefore cannot cancel a single adjacent syllable, and two adjacent syllables from its factor conjugate that power.
For \(i\ge1\) each nonzero power of \(z_i\) has at least four syllables, leaving interior syllables intact and proving freeness.
The sign separates the odd terms of \(P_i\) from the square.
Within \(H_i\) the even products include \(z_i^2\) and the two generators of \(K_0\) with no cancellation, generating exactly \(K_0\times\langle z_i^2\rangle\).
The next odd terms generate this same subgroup after restriction.
The stated cosets are distinct by the order of \(z\) modulo \(\langle z_i\rangle\).
The coefficient sum per scalar copy is at most \(8/16\), so these support tests keep \(I-T_i\) bounded below and give no infinite Gram example.

I found no unresolved substantive source input at these uses.
I checked the selected inputs against [R2041](Yin_R_A2041_v1.md#finding), [R2042](Yin_R_A2042_v1.md#finding), [R2050](Yin_R_A2050_v1.md#finding), [R506](Yin_R_A0506_v1.md#finding) and [R1173](Yin_R_A1173_v1.md#finding), reusing their coverage for the underlying results without a new audit of the original papers or arithmetic constructions.
The extension to unbounded shifts and varying actions was checked here directly.
C2086 supplies only the comparison of action classes and scales.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2094_v1.md#statement) | All hypotheses and conclusions, including uniformity in (2)–(4), the subgroup cost (12) and the precise tests in (13). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2094_v1.md#argument) | Whole proof, including trace conventions, compressed iteration, Gaussian action, (8)–(11), order of limits, comparable forms, support example and remaining limits. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Signed products, fixed bounds, injectivity and the uniform lower bound on singular mass. |
| [Finding](#finding) | [C2075](../../claims/Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Coset Gram decomposition, recursion, sign kernels, support counts and both form comparisons. |
| [Finding](#finding) | [C2083](../../claims/Yin_C_A2083_v1.md#decision-reviewed-interval-loss) | Restriction to the support group, symmetric labels, (6) and the bounded displacement argument extended in C2094. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Two-generator embeddings, finite presentation, torsion-freeness and absence of finite quotients in the example. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Negative boundedly invertible examples on the finitely presented group \(V_*\) at a chosen finite scale. |
| [Finding](#finding) | [C2086](../../claims/Yin_C_A2086_v1.md#statement) | Comparison only with the nilpotent quotient and unitriangular image tests. |
