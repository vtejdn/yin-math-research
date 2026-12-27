---
author: Yin
---

# First-power comparison with missing observations and arbitrary strict layers

## Finding

On 2026-12-27T14:40 UTC an isolated agent for Yin independently checked the entire statement and argument of [F0766 v1](../../claims/Yin_C_F0766_v1.md#statement) as fixed in the [candidate decision](../../claims/Yin_C_F0766_v1.md#decision-first-power-candidate) of 2026-12-27T14:36.
The reviewer had no part in development and received the fixed candidate, its specified mathematical inputs and the review instructions, without development discussions, defenses or prior findings.
The review checked the cited arguments at the interfaces below, including the underlying row and interpolation estimates where the hypotheses change.
It uses the established singular laws and probability estimates at those scopes without a new audit of their external sources.

**The proof establishes all three relations (9)** with the stated simultaneous quantifiers and linear dependence on \(\theta\).
I found no mathematical gap requiring repair and no missing source for the changes made in this claim.
The assertion concerns one prescribed regular level and the stated fixed tolerances.
It gives no comparison on a complementary noiseless direction and makes no decision about convergence in the full Task.

### The two systems

The fixed substitution acts invertibly on each amplified ideal with image the corresponding forward space.
Replacing the normalized drift using the substitution identity and separating the first noise gives \(\mathscr Q_2=\sum_{j>0}A_j\mathscr J_1\) and \(\mathscr Q_1=\mathscr Q_2+\operatorname{span}_{j>0}\{A_j\}\).
Separating the last noise gives \(\mathscr J'_1=\sum_{j>0}\mathscr T' B_j\), which together with \(I\) spans \(\mathscr R'\).
These calculations precede the choice of any middle selector.
Substitution on the primed row spaces maps the amplified terminal space bijectively to the input algebra.
Thus the square systems used in the inverse repairs admit invertible substitutions, also under a nonzero common rescaling of the noises for the fixed principal complements.

The localized inverse argument uses strict dimension growth on \(\ker t\) in addition to the joint lower bound with \(t\).
Here this follows from the minimal trace representation.
Indeed for \(E\subseteq\ker t\) put \(F=\sum_{j\ge0}V_j E\).
The substitution gives \(\dim F\ge\dim E\).
In case of equality the annihilators satisfy \(F^\perp B_j\subseteq E^\perp\), and at auxiliary order \(a\) multiplication by the primed substitution \(U'\) takes \((F^\perp)_a\) onto \((E^\perp)_a\).
Consequently \((E^\perp)_a\) is stable under right multiplication by each \((U')^{-1}(B_j\otimes e)\) for auxiliary units \(e\).
It contains the identity since \(E\subseteq\ker t\), so it contains the generated algebra and \(E=0\).
The same reasoning applies on regular limits.
Thus localization can indeed use the full \(tG_V\) even if the noises have a joint kernel.
The claim's closing statement about the lower bound concerns joint injectivity with the observation.
The localized estimate also has the minimality it requires here.

### Simultaneous tests

In the individual trace system the recovered noise rows are \(\sum_{j>0}\mathscr T A_j=\mathscr J_1\).
The [finite kernel argument](../../claims/Yin_C_F0622_v1.md#noise) and [recovery before further quotients](../../claims/Yin_C_F0622_v1.md#reconstruct) retain these rows even when the common noise kernel is nonzero.
The omitted supports can be deleted before choosing a fixed positive observed fraction.
For fixed sets and mask, the extra columns are translations of total dimension \(o(n)\) determined independently of the fresh rectangle.
The copied-row bound allows its exponential rate to be increased before choosing the fraction of large coordinates.
In the [projected Gaussian comparison](../../claims/Yin_C_F0700_v1.md#cross) one can likewise decrease the small-ball threshold and the row coupling error for the required rate.
The common input tests are paid for once.
This absorbs \(2^n\) masks without requiring a reserved interval of zeros, since no all-site exterior estimate is being used.
Taking the union of exceptions for a maximum-volume basis on each bounded truncation of the observation unit set multiplies the exceptional fraction by at most the fixed stack dimension.
At fixed size the exceptional sets have a constant subsequence as the truncation increases.
Homogeneity includes rows with zero observed quantile.

For the second power this uniformity allows testing every output row after multiplication by each \(A_j\).
The preceding span of \(\mathscr Q_2\) gives the needed count in every source set of the prescribed size.
In the [abstract correction](../../claims/Yin_C_F0670_v1.md#transport) only source coefficients need a bound.
The projected observation has residual at most \(\theta\) after adjoining \(Z_0\) extended by zero and the missed axes.
Projecting further off the full observed inverse range costs at most \(\eta n+\dim Z_0+o(n)\) in rank.
The subsequent [subset and pivot comparison](../../claims/Yin_C_F0583_v1.md#transfer) uses a uniform bound on disjoint cuts, with rank cost controlled by the maximal pivot order.
It does not sum the rank losses over all subsets.
This permits fixed \(\eta\) small enough for the final rank allowance.

### Single-column variation

In the orientation of row \(i\) the two physical changes are \(d_{il,j} A_jx_l\) and \(\sigma_j\bar d_{il,j} B_jy_l\).
Division by the first scalar on passing pairs gives precisely \(q_{il,j}\) in both orders, with the diagonal \(i=l\) outside the test.
At each row \(b\) successive disjoint maximum-volume bases remove at most \(bD_*\) columns for pair dimension \(D_*\).
For a surviving passing column with nonzero direction, testing each basis by a functional gives one witness of size at least \(1/(2nD_*)\) times the modulus of that functional on the normalized direction.
Summing removals and the \(o(n^2)\) failed positions proves the stated typical-column bound for each list.
If both components vanish, evaluation into the physical systems kills the two sources and the repaired inverse identities give the rank bound directly.

For each prescribed choice expose the records at the tested column, the possible phase site and the menu centers, keeping them out of the fresh rectangle.
The ratios are then fixed for the test.
The [common bounded sample](../../claims/Yin_C_F0631_v1.md#pilot) encodes the row spans without listing a deleted set at every row.
The [adaptive tables](../../claims/Yin_C_F0631_v1.md#tables) use the same candidates at all intensities by splitting the common mark and using each marginal bound separately.
There is no conditioning on success of a data-dependent choice.

At a putative rank failure of size \(\nu n\), dropping the missed scalar rows costs at most \(\eta n\).
The repair kernels and vanishing constraints at the omitted and fresh inputs leave at least \(\nu n/2\) directions after choosing the preceding losses small enough.
Maximum-volume selection of \(\lfloor\nu n/3\rfloor\) observed rows permits an exact correction of size \(n^{O(1)}e^{-1024h}\) in source coordinates.
With the prediction coefficients held fixed this map is still onto those scalar rows in the kernel of the complementary equations.
The correction moves each projected residual only along the tested direction.
Counting the prediction coefficients adds at most \(\dim Z_0\) old variables, so the linear saving persists.
The degree can be taken after the exponential rate for the menus and discrete choices, followed by the small fresh fraction and the finite intensities.
Thus \(\eta\) can be fixed before the menu rate and dimension.
Exceptional columns may depend on the solution.

### Assembly and precision

Associativity intertwines the primed system by \(C\mapsto[E\mapsto y_l'(EC)]\) and \(Q\mapsto[T\mapsto y_l'(TQ)]\).
On \(B_j\) the output is \(V_jy_l'\).
Both this intertwining and inclusion of the second power into the first pass through the repaired inverses modulo rank alone.
Extending the basis by independent \(A_j\)'s therefore gives \(D_i(A_j)=-q_{il,j}V_jy_l'\) on those generators.
For a dependent generator subtraction followed by localized inversion on finitely many cells yields the same estimate up to the stated error off the allowed fraction of sites.

Write \(M=\|s_l|_{\mathscr J_1}\|\).
For \(M\le\theta e^{8192h}\), localization bounds the diagonal \(D\) up to the allowed rank and error, so the zero replacement works.
Otherwise \(D/M\) has bounded singular values outside the preceding rank allowances.
The filter at \(u_0=e^{5000h}\theta/M\) dominates the normalized source errors with polynomial room.
The disjoint cuts remove \(D\) by right projection and use the observed row together with the noise stack.
Their precision \(u_0e^{8h}n^{O(1)}\) restores to \(\theta e^{O(h)}\).
Common rescaling preserves the observation-distance hypothesis with the same rescaling of \(\theta\).
When a power is zero, the maps on that power are zero.

Finally (D-trunc) permits a further subsequence with the realized average \(a_n\) tending to zero almost surely.
At most \(n\sqrt{a_n}\) sites exceed \(a_n^{1/4}+1/n\) in some letter for large \(n\).
Their axes cost sublinear rank, and the retained equations use the actual diagonal exactly.
Within-size independence suffices for the conditional tests and bounded convergence returns the asserted probability limit.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0766_v1.md#statement) | All stated flags, laws, lists, tolerances and simultaneous quantifiers in the implication from (7). |
| [Finding](#finding) | [Systems](../../claims/Yin_C_F0766_v1.md#argument) | First two powers, primed dual, observation and inverse repairs. |
| [Finding](#finding) | [Site maps](../../claims/Yin_C_F0766_v1.md#first) | All three relations (9), domains, rank, site and column exceptions, and precision. |
| [Finding](#finding) | [Variations](../../claims/Yin_C_F0766_v1.md#steps) | Entire argument including masks, predictions, simultaneous variation, assembly and diagonal reduction. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [Realization](../../claims/Yin_C_F0762_v1.md#statement) | Original samples and free injectivity. |
| [Finding](#finding) | [Physical flag](../../claims/Yin_C_F0628_v1.md#actions) | Three groups and strict layers. |
| [Finding](#finding) | [Signed tuple](../../claims/Yin_C_F0653_v1.md#signed) | Fixed channel coordinates and signed transpose. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0653_v1.md#flip) | Auxiliary substitution and channel bases. |
| [Finding](#finding) | [Ordinary set](../../claims/Yin_C_F0683_v1.md#transport) | Omissions, Gaussian lists and scale. |
| [Finding](#finding) | [Extra columns](../../claims/Yin_C_F0758_v1.md#regular) | Full equations and independent probe lists. |
| [Finding](#finding) | [Phase menus](../../claims/Yin_C_F0762_v1.md#transfer) | One incident site when prediction is zero. |
| [Finding](#finding) | [Predictions](../../claims/Yin_C_F0755_v1.md#menu) | Incident records and menu size. |
| [Finding](#finding) | [Candidates](../../claims/Yin_C_F0631_v1.md#fresh) | Two-candidate laws, cutoffs and splitting. |
| [Finding](#finding) | [Individual ideals](../../claims/Yin_C_F0688_v1.md#algebra) | First two powers, trace system and dual only. |
| [Finding](#finding) | [Module actions](../../claims/Yin_C_F0683_v1.md#regular) | Normalized left and right regular actions. |
| [Finding](#finding) | [Localization](../../claims/Yin_C_F0631_v1.md#observability) | Singular laws and localized inversion with the observation. |
| [Finding](#finding) | [Row copies](../../claims/Yin_C_F0700_v1.md#cap) | Pattern count with masks. |
| [Finding](#finding) | [Rectangular estimate](../../claims/Yin_C_F0700_v1.md#statement) | Weighted estimate and projected probability bound. |
| [Finding](#finding) | [Second power](../../claims/Yin_C_F0688_v1.md#second) | Individual estimate (6) and source variation (7). |
| [Finding](#finding) | [Old projection](../../claims/Yin_C_F0631_v1.md#transport) | Second observation range and subset comparison. |
| [Finding](#finding) | [Paired variation](../../claims/Yin_C_F0688_v1.md#pair) | Equation (8) with actual oriented increments. |
| [Finding](#finding) | [Column counts](../../claims/Yin_C_F0688_v1.md#count) | Successive bases and zero directions. |
| [Finding](#finding) | [Exact correction](../../claims/Yin_C_F0688_v1.md#variation) | Rank restrictions and scalar surjectivity. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0688_v1.md#interpolation) | Complementary rank and polynomial count with fixed tolerances. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_F0688_v1.md#first) | Equations (12) and (13) on the first power. |
| [Finding](#finding) | [Input transfer](../../claims/Yin_C_F0631_v1.md#inputs) | Schur lifts, disjoint cuts and consistency. |
| [Finding](#finding) | [Filter precision](../../claims/Yin_C_F0671_v1.md#transport) | Thresholds after normalizing the first restriction. |
| [Finding](#finding) | [Conditional diagonals](../../claims/Yin_C_F0722_v1.md#diagonal) | Subsequence reduction and initial omissions only. |
