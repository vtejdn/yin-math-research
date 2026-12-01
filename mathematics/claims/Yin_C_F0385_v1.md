---
author: Yin
---

# Ordinary determinants of positive-frame Hermitian Wigner pencils at prescribed real energies

<a id="statement"></a>
## Arbitrary fixed auxiliary dimension under two moments

Let \(D,A_1,\ldots,A_g\) be fixed Hermitian \(q\)-square matrices for any fixed \(q\ge1\), and set
\[
       H_N=D\otimes I_N+\sum_{j=1}^g A_j\otimes W_{j,N},
       \qquad H_\infty=D\otimes1+\sum_{j=1}^g A_j\otimes s_j .
\]
The independent original Hermitian Wigner colors have fixed centered upper laws of squared-modulus variance one and fixed independent centered real diagonal laws with finite second moments, all at the \(N^{-1/2}\) normalization and with arbitrary cross-dimensional coupling.
The \(s_j\)'s are independent standard semicirculars.
For an index set \(J\) define the complex coefficient frame
\[
           \chi_J=\inf_{\|f\|=\|e\|=1}
                     \sum_{j\in J}|f^* A_j e|^2
                      \qquad(f,e\in\mathbb C^q).
\]
Assume either of the following original models.

* All coefficient matrices including \(D\) are real symmetric, every original upper law is real, and \(\chi_{\{1,\ldots,g\}}>0\).
* For some \(J\) with \(\chi_J>0\), every original upper law in \(J\) has positive definite real covariance in \(\mathbb C\).
  The remaining independent colors may have any permitted complex upper law and all the coefficient matrices may be complex Hermitian.

Then at every prescribed real \(E\) the ordinary determinant satisfies
\[
  \frac1{qN}\log|\det(H_N-E)|\ \longrightarrow\
       u(E)=(\operatorname{tr}_q\otimes\tau)\log|H_\infty-E|
                   >-\infty
\]
in probability through all dimensions and almost surely along the entire dyadic sequence under each coupling.
Under every coupling the full almost-sure limsup equals the displayed value.
The event of probability one may depend on \(E\).
No positive or fluctuating diagonal direction, extra upper moment, spectral gap or stable positive Dyson branch is assumed; the theorem includes a fixed point in the free spectrum.
The [positive-frame middle estimate](Yin_C_F0187_v3.md#statement) and [physical rectangle theorem](Yin_C_F0194_v17.md#statement) serve distinct purposes in the proof.
The [real size-three positive-frame comparison](Yin_C_F0194_v27.md#decision-two-mode-free-gap-reviewed) gives additional least-value information at its own scope; the present consequence addresses the ordinary logarithm at arbitrary fixed \(q\).

<a id="argument"></a>
<a id="trim"></a>
## Trimming to a logarithmic number of bottom values on actual principal prefixes

Throughout use the actual original physical order with channel size \(q\).
Write \(p_a(M)\) for the product of its \(a\) largest singular values and \(t_a(M)\) for its \(a\)-th ascending singular value, counting multiplicity.
Take \(H=\lceil\log^2(N+3)\rceil,\ n=N-4H,\ b=\lceil N^{4/5}\rceil,\ n_0=n-b\); the use of \(H\) without a subscript in the proof denotes this integer.
All prefix matrices \(M_m\), \(n_0\le m\le N\), are restrictions of \(H_N-EI\) at the common original scale.
Native \(m^{-1/2}\) scaling differs by the scalar factor \(\sqrt{m/N}\to1\), after dividing the deterministic drift by this factor.
The [positive-frame uniform middle theorem](Yin_C_F0187_v3.md#statement) has constants independent of that deterministic drift.
It gives \(t_{j+1}(M_{n_0})\ge c j/N\) simultaneously for \(j\ge4q\lceil n_0^{3/4}\rceil\) except with a summable failure, and it gives \(\nu_{|H_\infty-E|}([0,t])\le Ct\) near zero.
In particular the free affine pencil has an invertible affiliated evaluation and a finite log here.
Its weak clipped singular limits and positive-log tail control are the [ordinary finite-variance ones](Yin_C_F0186_v4.md#statement).
For these fixed clips the padded prefix and the full physical matrix differ by rank \(O_q(b+H)=o(N)\).
The descending singular values of a principal compression are bounded by those of the full matrix, so its original positive-log excess has the same upper-tail control.

For each \(h=H,2H\), start at \(n_0\) with deficit \(qb+h\).
The old top log \((qN)^{-1}\log p_{q n_0-(qb+h)}(M_{n_0})\) tends to \(u(E)\) in probability and almost surely along dyadics.
Indeed bounded clipping and the \(o(N)\) omitted mass give the free clipped integral.
Any loss below a fixed small lower clip \(d_0\) on the retained indices is bounded after normalization by \(O(d_0)\), by summing \(\log(d_0N/(cj))\) for \(qb+h\le j\le d_0N/c\).
All those indices are above the required \(N^{3/4}\) threshold.
The positive tail omitted or left beyond a large fixed upper clip is controlled as above and the free clipped limit tends to the free log.
This argument uses no lower estimate yet for the last \(qb+h\) values.

For each physical addition of \(q\) new rows and \(q\) new columns use the [two-border volume inequality](Yin_C_F0366_v1.md#statement) on the true principal matrix.
If the old retained product has deficit \(d\), the two old singular projections there have ranks \(d-q,d\).
At this step the retained index gains \(2q\), reducing its deficit by \(q\).
On any such old projection \(P\) of rank \(d'\ge d-q\) and for any unit new channel \(e\), the formal observation on independent raw old-to-new columns, before normalization, is the projection of
\[
       (\,\sum_j A_j e\,g_{j,i}\,)_{1\le i\le m}.
\]
In the real case the old eigenvectors and new channel tests are real.
In the complex case they may all be complex.
On formal inputs restricted to the active colors \(J\) its complex singular map onto this old space has every singular value at least \(\sqrt{\chi_J}\), since \(\sum_{j\in J}(A_j e)(A_j e)^*\ge\chi_J I\) in each old physical block.
The active support in the complex case is a full plane at each such edge.
In the real case the same matrix inequality on real vectors gives the directly usable real projection.
The [independent supported-block projection estimate](Yin_C_F0367_v7.md#support) therefore provides a floor \(c\sqrt{d'/N}\) except with \(Ce^{-c'd'}\) conditional probability for each fixed channel \(e\).
Conditioning on the actual other colors only translates a tested projection.
This estimate does not require the old frame to consist of low eigenvectors.
The expected squared Hilbert--Schmidt norm of either whole projected border given the old matrix is \(O_q(d/N)\), since the covariance of each row block is bounded and distinct old sites are independent and centered.
Markov and a real or complex sphere net of spacing \(c e^{-t d}\) give this floor simultaneously for all \(e\) except with \(Ce^{-c''d}\), by taking \(t>0\) small relative to \(c'\) and \(q\).
Here the Markov upper cutoff on the operator norm is \(C e^{t d}\sqrt{d/N}\).
The two projections use the same true reflected border and their failures are paid by a union bound.

The volume inequality now costs at most \(C_q+q\log(N/d)\) in the negative log at each of \(b\) additions.
The sum is at most \(O_q(b\log N)=o(N)\), and the sum of the conditional failures over the arithmetic progression \(d\ge H\) is \(O(e^{-cH})\).
This gives the lower comparison for both \(p_{qn-H}(M_n),p_{qn-2H}(M_n)\).
Their matching upper bounds follow by fixed clipping on the terminal prefix, its \(o(N)\) deletions and the original positive-log control.
Consequently, in both modes,
\[
 (qN)^{-1}\log p_{qn-j}(M_n)\to u(E)\quad(j=H,2H),\qquad
                  (H/N)\log^- t_{2H+1}(M_n)\to0 .
\]
For the last inference subtract the two log products; when \(t_{2H+1}<1\), each of the \(H\) additional factors in the longer product is no larger than \(t_{2H+1}\).
Everything is at the same normalization and terminal prefix.

<a id="algebra"></a>
## The coefficient frame detects every auxiliary Schur direction

In the real case let \(J\) be all the colors.
The condition \(\chi_J>0\) is exactly \(\operatorname{span}_{\mathbb C}\{A_j e:j\in J\}=\mathbb C^q\) for every nonzero \(e\), by compactness of the two unit spheres.
The complex span \(\mathscr S\) of the \(A_j,\ j\in J\), contains an invertible matrix.
Indeed take a maximum-rank combination; if singular, a unit right null vector and a unit left null vector admit a direction in this span coupling them nontrivially.
In separate left and right singular bases the principal minor including this kernel entry and the nonsingular old subblock acquires a nonzero linear term under that perturbation.
This contradicts maximality.
Since the determinant polynomial in the coefficient scalars is therefore nonzero, some real linear combination \(A_*\in\mathscr S\) is also invertible.
A scalar substitution at \(t A_*\) consequently makes \(M=D-EI+tA_*\) invertible for sufficiently large real \(t\).

Write the free inverse with all original variables as \(G=(D-EI+\sum A_js_j)^{-1}\).
The scalar free semicirculars realize their [affiliated scalar free field](../audits/literature/MSY23/Yin_U001.md#msy23-u001).
The matrix pencil is full already by the above invertible scalar substitution and its rational inverse in this field agrees with the affiliated one.
For any auxiliary matrix \(C\) define its tested raw blocks
\[
               K_{jk}(C)=\operatorname{Tr}_q(C^\mathsf T A_j G A_k),
                       \qquad j,k\in J .
\]
Here \(\operatorname{Tr}_q\) contracts just the coefficient entries; the transpose convention corresponds to the real functional \(\operatorname{Tr}(C^\mathsf T H)\) on symmetric or Hermitian outputs, or equivalently to replacing \(C\) by its transpose as the test parameter.
If all \(K_{jk}(C)\) were scalar, expand the rational identities at the invertible scalar substitution \(M\), freezing other colors there and allowing arbitrary independent noncommuting increments in the \(J\) variables.
The expansion of \((M+\sum_{j\in J}A_j y_j)^{-1}\) at \(0\) has coefficients of every nonempty word equal, up to alternating sign, to
\[
           (M^{-1}A_{i_1})\cdots(M^{-1}A_{i_d})M^{-1}.
\]
This formal inverse is obtained by the geometric series and is uniquely determined by the constant inverse \(M^{-1}\).
Scalar rational identities have all these nonconstant coefficients zero, by evaluation in the free algebra of nilpotent letter shifts on words up to each fixed depth.

The unital algebra generated by \(M^{-1}A_j,\ j\in J\), is all \(M_q(\mathbb C)\).
Here is an elementary finite-dimensional proof.
The span of the generators is still transitive on every nonzero vector, so the generated algebra \(\mathscr A\) is transitive, and its adjoint algebra is transitive as well: otherwise some pair of nonzero vectors would annihilate every scalar matrix element of the algebra in one orientation.
Take a nonzero matrix \(B\in\mathscr A\) of minimum positive rank.
For every \(Y\in\mathscr A\), \((BY)|_{\operatorname{ran}B}\) is scalar there.
Otherwise subtract an eigenvalue times \(B\) from \(BYB\); the result is in \(\mathscr A\), nonzero and of smaller rank.
For fixed nonzero \(w\in\operatorname{ran}B\), transitivity gives \(B\mathscr A w=\operatorname{ran}B\), while the scalar property puts it in \(\mathbb Cw\).
Thus \(B=uv^*\) has rank one.
Products from \(\mathscr A B\mathscr A\) span all rank-one matrices by the two transitivities, proving the assertion.
The span of the nonempty words in the generators is a nonzero two-sided ideal of this full algebra and so is the full algebra too.

It follows that \(\operatorname{Tr}(C^\mathsf T A_j U M^{-1} A_k)=0\) for every scalar matrix \(U\) and every \(j,k\in J\).
Nondegeneracy of the bilinear trace pairing gives \(M^{-1}A_k C^\mathsf T A_j=0\) for all these \(j,k\).
Taking the invertible combination \(A_*\) on both sides gives \(C=0\).
This proves in particular that every nonzero real symmetric or Hermitian functional in the respective models has a nonscalar raw kernel using only the actual active support colors.
It is a condition on the original finite channel matrices and is independent of the position of \(E\) in the free spectrum.


<a id="panels"></a>
## Bounded physical corners and old vectors after site exclusions

Fix two disjoint deterministic equal-size panels in a finite equal partition of each old prefix.
The original Wigner tuples with these projections converge in bounded trace tests to the free semicircular tuple free from these coordinate projections: after fixed upper truncation leading tree pairs traverse each edge in opposite directions and give its absolute variance.
The deterministic labels at distinct tree vertices give the free diagonal trace recurrence.
The original two-moment truncation, including the negligible diagonal, costs arbitrarily small normalized Hilbert--Schmidt error at fixed bounded resolvent height.
Use the bounded signed inverse regularization \(F_t(H)=(H-E)((H-E)^2+t^2)^{-1}\), equivalently \(F_t(M)=M(M^2+t^2)^{-1}\) on a shifted matrix \(M\).
The zero-height free inverse exists by the middle theorem.
For every nonscalar affiliated entry \(B\) of the physical matrix tests above, its compression between the two distinct free coordinate panels is nonzero.
If it vanished, symmetry under permutations of the equal panels fixing the semicircular algebra would kill every off-diagonal panel corner of \(B\).
Then \(B\) commutes with the nontrivial diagonal panel projections, as does its bounded transform.
For any bounded element \(T\) of the free scalar algebra and such a projection \(p\),
\[
 \|Tp-pT\|_2^2=2\tau(p)(1-\tau(p))(\tau(T^*T)-|\tau(T)|^2).
\]
Thus the transform and \(B\) would be scalar, a contradiction.
This proves a positive singular-count and singular-size margin for a raw corner at every unit auxiliary functional.
Continuity in measure and compactness make it uniform on the respective real unit sphere of functionals.
The common prefix variance approaches one and fixed-height bounded tests vary continuously in that factor; the same conclusions hold for the relevant prefixes.

To pass to a genuine full physical inverse, or the signed top inverse after excluding \(r\le2H\) small eigenvectors, first take \(\epsilon>0\) small in the free upper count \(\nu([-\epsilon,\epsilon])\le C\epsilon\) for the shifted Hermitian matrix.
On every old terminal prefix the true count there is at most \(C'\epsilon N\) with exponentially small failure at fixed tolerance, allowing an arbitrarily small enlargement of \(\epsilon\).
This follows from fixed continuous upper test functions, weak tracial convergence of the two-moment prefix and normalized bounded differences for ordinary interval counts or bounded-variation majorants when an independent upper row changes.
There are \(O(N)\) such prefixes to union over, and all have size \(N-o(N)\).
The low spectral space and the \(r\) old omitted directions thus cost only \(O_q(\epsilon N+r)\) in raw corner rank.
Off \([-\epsilon,\epsilon]\) replacing the inverse by \(F_t\) costs at most \(t^2/\epsilon^3\) in norm, hence a fixed multiple in each finite raw block.
Choose \(t\) small after \(\epsilon\) to retain the positive free singular margins.
At that fixed height the finite regularized corners have the corresponding trace-law margins by the above bounded tracial comparison, simultaneously over a fixed finite fine net of \(C\).
Changing one independent upper-row group changes each signed resolvent by bounded rank and preserves uniform boundedness, giving exponential concentration of the normalized bounded singular tests.
The fixed net then extends to the entire unit sphere by the bounded approximants.
The choices of positive rank and height have no dependence on \(N\) and do not require individual local resolvent estimates.

For a genuine new site use the physical stack \(\mathcal Z(g)\) with old site block \(\sum A_j g_{j,i}\); the raw \(g\)'s here omit the factor \(N^{-1/2}\).
If \(c,d\) are supported on the two different macroscopic panels, define
\[
  H(c,d)=\tfrac12\bigl(\mathcal Z(c)^*G_{\rm top}\mathcal Z(d)
                        +\mathcal Z(d)^*G_{\rm top}\mathcal Z(c)\bigr).
\]
In the real model all matrices and probes may be real and this output is real symmetric.
In the complex model take probes only in the active \(J\)-colors, where all complex directions in the true real support are available.
Pairing the output against a Hermitian \(C\) is the real part of its raw two-panel matrix element.
The chosen complex left probe has a free phase, so the real support function detects its full complex singular norm; in the real model all raw tested matrices are already real.
Project away the low-rank error ranges of all the finitely many raw blocks, realifying when necessary.
Each further \(o(N)\) prescribed real linear constraints and \(o(N)\) removed physical site labels preserve a positive linear fraction of singular values above the chosen margin for some raw block at every unit functional.
The actual dense evaluations are bounded by the bounded approximants there.
By finite-dimensional real convex duality their balanced convex hull contains a fixed ball in the full symmetric or full Hermitian space.
In particular \(I_q-e_1e_1^*\) and \(I_q\) are bounded-weight sums of a bounded number of such evaluations even after these restrictions.

There is a second, separate role for the [positive-frame rectangle comparison](Yin_C_F0194_v17.md#statement).
On the terminal old \(n\)-block every prescribed subset \(I\) of \(o(N)\) physical labels has
\[
    s_{\min}(M_n[I^c,I])\ge c/\sqrt N
\]
simultaneously outside exponentially small failure.
Indeed extend \(I\) arbitrarily to a set of size \(\lfloor\delta n\rfloor\) in that theorem and restrict its input to \(I\); its tested rows remain within \(I^c\).
The same native rescaling preserves a fixed constant here.
The common guard \(\|H_N-EI\|\le C N^2\) costs \(O(N^{-3})\) by the full finite-variance Frobenius estimate.
If a true unit vector \(v\) has \(\|M_n v\|=o(N^{-1/2})\), then
\[
       c\|v_I\|/\sqrt N
       \le \|M_n v\|+\|M_n\|\,\|v_{I^c}\|.
\]
Consequently \(\|v_{I^c}\|\ge c' N^{-5/2}\) for all these sets and all such vectors with the displayed residual below \(c/(4\sqrt N)\).
This polynomial lower bound suffices for the terminal coefficients and is independent of resolvent delocalization at individual old sites.

<a id="terminal"></a>
## The arbitrary-channel terminal using one active coordinate per site

Write \(t_i=t_i(M_n)\).
Choose the largest \(r\le2H\) with \(t_r<N^{-A H}t_{r+1}\) for a sufficiently large fixed \(A\), or \(r=0\) if there is none.
On the positive preceding products \(t_{2H+1}>0\).
Iterating the remaining adjacent ratios yields
\[
 p_{qn-r}(M_n)\ge p_{qn-2H}(M_n)\min(1,t_{2H+1})^{2H}
                             \exp(-C A H^3\log N).
\]
At \(r>0\) every vector of the signed bottom eigenframe \(V\) has residual \(\le t_r\le CN^2 N^{-A H}\), so the rectangle conclusion just proved applies to it.
Set \(G_{\rm top}\) to the inverse on its orthogonal complement and zero on this frame.
At regular incoming prefixes use the actual full inverse before the first failure.
Pre-expose the genuine diagonals and edges among the final \(4H\) sites, independently of their cross columns to the first \(n\) old sites.
When \(r>0\), insert the first \(l=r\) new sites simultaneously, leaving one active auxiliary coordinate \(e_1\) at each site.
At \(r=0\) start instead with the old determinant.

The normalized initial determinant after division by the old top product is, up to a scalar of modulus one,
\[
 \det\begin{pmatrix}
  D_r&N^{-1/2} V^*\mathcal Z(g)\\
  N^{-1/2}\mathcal Z(g)^*V&D_{\rm int}-N^{-1}\mathcal Z(g)^*G_{\rm top}\mathcal Z(g)
 \end{pmatrix}.
\]
It has degree at most \(2q\) in each of the \(l\) mutually independent actual column groups; the top part in every group uses all its new rows and columns towards the old sites and costs \(N^{-ql}\).
We verify the arbitrary fixed \(q\) hypotheses of the [simultaneous initial box construction](Yin_C_F0362_v9.md#many-power-boxes) in its Hermitian one-active-coordinate form.
Take \(K=\lfloor N^{1/8}\rfloor\) alternatives at every site.
On active input colors reserve two disjoint maximum-volume coordinate bases for each alternative at every site for the whole real list of entries of \(V^*\mathcal Z(g_j)\), of real dimension at most \(2qr\).
Use scalar real basis coordinates in the actual support, and exclude all physical site labels of each previous basis.
All the early reserves cost \(O_q(H^2K)\) old labels.
A basis is for the actual rank on the then allowed complement; its coordinate determinant maximization bounds every expansion coefficient of a later coordinate by one.

On the common remaining set choose one real-supported unit witness \(g_j^0\) per new site so its active complex columns \((V^*\mathcal Z(g_j^0)e_1)_j\) have complex volume at least \(N^{-C r}\).
Indeed for every unit old column combination \(Vw\), the frame gives
\[
 \sum_{i\notin I,\,a\in J}
              |(Vw)_i^*A_a e_1|^2
       \ge \chi_J\|(Vw)_{I^c}\|^2\ge c N^{-5}.
\]
In the real case the old eigenvectors and the orthogonal tests \(w\) are real, and the same expression applies with real inputs.
For the planar case the active real support is the whole complex coordinate space; a supported real-basis unit vector combination can realize the modulus of this coefficient norm, or at least its larger real component.
Thus each successive column can have component at least \(cN^{-5/2}\) in any chosen remaining unit perpendicular old direction.
The product gives the volume bound.
On each reserved basis reproduce the *entire* linear list for \(g_j^0\) exactly with actual real coordinates and polynomially bounded coefficients, by expanding the common remaining inputs on the maximum-volume image basis.
This reproduces both its parts and its true row adjoint.

Use two early slots and \(q-1\) matched late pairs per site in each alternative.
Each pair realizes the target \(I_q-e_1e_1^*\) by the convex representation in the physical corners above.
Require both old bottom linear observations and all ordered mixed bilinear entries with earlier early or unmatched late probes to vanish on the new dense panel vectors, using real and imaginary parts in the Hermitian case.
The number of constraints per probe is \(O_q(HK)\).
As in the [physical one-active-coordinate comparison](Yin_C_F0376_v15.md#boxes), replace its first member by a maximum-volume sparse combination preserving its finite list of all actual linear and ordered mixed entries and all matched entries against the second member.
Then sparsify the second against the already sparse first and the earlier probes.
This retains every required actual value, and different terms of a single paired representation never occur together.
The two members of a pair lie on disjoint panels and all earlier physical supports are forbidden at subsequent pairs.
In total this consumes \(O_q((HK)^2)=o(N)\) labels and polynomial \(\ell^1\) costs per slot, within the rank and rectangle budgets.

At zero old bottom the \(r\) old rows and \(r\) old columns require all \(2r\) early linear observations.
Every late linear, early--late quadratic and unmatched late quadratic is exactly zero in this polarization.
The \(q-1\) matched complementary matrices at each site leave precisely its active first row and first column.
Hence the polarized coefficient after summing the representations is, up to one sign and nonzero fixed factorials per site, the squared absolute determinant of the active old columns, at least \(N^{-C H}\).
For \(q=1\) the complementary list is empty and the same expansion uses only the active linear factors.
Restoring \(D_r\), each group of terms using \(a\ge1\) of its signed entries must use exactly \(a\) additional early--early quadratics.
The signed bottom contributes \(t_r^a\), each such quadratic costs at most \(\max(1,t_{r+1}^{-1})\) times a fixed polynomial in \(N\), and all other terms cost at most \(N^{C_q H}\) including the determinant order \(O_q(H)\).
Taking \(A\) large in the relative gap makes their sum smaller than half the zero-bottom lower bound.
Expansion over the real coordinates, the bounded representation weights and \(N^{-ql}\) all cost at most a further \(N^{C_q H}\).
Thus for every product of one alternative per site there is a coefficient of modulus at least \(N^{-C_q H}\) on \(2q\) distinct physical old sites in each original column group.


<a id="return"></a>
## Independent original coordinates and ordinary limits

Each physical active edge is one vector of fixed real dimension, with positive covariance on its true supported coordinates in these two branches of the theorem.
One may freeze all inactive fresh color coordinates or include them as extra independent supported components.
For the top degree \(2q\) on the active inputs a frozen coordinate only enters a lower term.
For each disjoint physical \(2q\)-tuple, contracting its top tensor with the differences of two independent copies on each of its \(2q\) distinct edges has second moment at least a constant times the squared real coefficient norm.
Its normalized square is uniformly integrable over tensors by the product of those \(2q\) squared endpoint norms, which is integrable by independence and the finite variances.
Thus a fixed positive fraction of disjoint coefficients survive at comparable widths except with exponential failure in their number.
Fair independent selectors of whole physical edge vectors then give the [fixed-degree sign interval estimate](../audits/literature/MNV16/Yin_U001.md#matching-rank) on the resulting multilinear polynomial, with failure \(K'^{-1/2+o(1)}\) at a constant fraction of the width for \(K'\) tested disjoint tuples.
No separate selectors are applied to the two parts of one planar atom.

For completeness the [reverse column estimate](Yin_C_F0362_v9.md#many-power-original-return) applies to the \(l=r\) simultaneous groups with dimension bound \(D_0\le 2(C_{g,q} N+1)^{2ql}+2\) for the real coefficient vectors on earlier box choices.
Before any draws all terminal nodes are good at threshold \(N^{-CH}/2\) by the product property.
When a parent has at least \(K/(l+1)\) good children, one real sphere functional chosen before the current original-column draw sees a fixed fraction of their tensors at width \(c/\sqrt{D_0}\) times that threshold, by its second and fourth moments.
Using the previous interval bound and converting back to maximum coordinate costs threshold \(c/D_0\) per depth.
The expected bad fraction evolves backwards by at most the factor \((1-1/(l+1))^{-1}\) plus \((K/(l+1))^{-1/2+o(1)}\), since a parent with too few good children has that many bad descendants in proportion.
This gives a true normalized initial determinant ratio at least \(N^{-C H^2}\) off \(O(l(K/(l+1))^{-1/2+o(1)})=N^{-1/16+o(1)}\) probability on the actual old guards.
No random reordering or Gaussian replacement of the actual new columns is made.

Each of the remaining terminal sites starts at a true invertible old prefix on success.
The one-site determinant ratio is a Schur determinant of size \(q\) with raw degree \(2q\).
The full-rank corner property, after omitting the \(O(H)\) already inserted terminal labels, supplies \(q\) matched pairs realizing \(I_q\), with all ordered mixed bilinears between different pairs zero.
The top polarization is a nonzero fixed multiple of \(\det I_q\).
The same real sparse replacement, fixed number of slots and \(N^{-q}\) scale give \(K\) disjoint coefficients of width \(N^{-C}\) after changing the fixed power.
The genuine one-site interval cost is \(N^{-1/16+o(1)}\) per site.
The old gap and number \(r\) of simultaneous initial sites are measurable before any original active cross column; once past that group, each regular index and successful preceding history are measurable before its own column.
The global norm guards and actual future-prefix guards are paid using their marginal union bounds, never conditioned on in a fresh test.
There are at most \(4H\) terminal sites, so these failures tend to zero through all sizes and their sum is finite on the dyadics.

Combining the starting principal product, its adjacent term and the terminal lower ratios gives the full lower log with \(O_q(H^3\log N/N)=o(1)\) additional normalized loss.
The [original fixed-clip upper bound](../ledger/Yin_L_F0061_v2.md#upper-limit) for the affine matrix and its positive-log tail control give the opposite bound under every allowed coupling.
This proves the ordinary limits in the statement.
The result does not claim a uniform inverse-polynomial least-value floor.

<a id="example"></a>
## A traceless family with no rank-one or positive definite coefficient combination

For every \(q\ge3\), take a real Hilbert--Schmidt orthonormal basis of the real traceless symmetric matrices as the whole independent noise coefficient list.
For complex unit vectors \(f,e\), summing squares in the real symmetric matrix-unit basis then deleting \(I/\sqrt q\) gives
\[
  \sum_j |f^* A_j e|^2
       =\tfrac12+\tfrac12\left|\sum_i f_i e_i\right|^2
                    -q^{-1}|f^*e|^2\ \ge\ \tfrac12-q^{-1}>0.
\]
Every nonzero real symmetric rank-one matrix has nonzero trace, and a positive definite real combination cannot be traceless.
This example works with identically zero diagonals, real atomic upper entries and any fixed real symmetric drift \(D\).
In particular with \(D=0\) the established comparison includes every energy in the interval \((-2\sqrt v,2\sqrt v)\), \(v=(q+1)/2-1/q\).
Indeed \(\sum A_j^2=vI\); the free partial moments from the semicircular Wick recursion are scalar Catalan moments with variance \(v\).
The free scalar spectral law is exactly that semicircle.
The theorem also covers the edges and energies outside this interval, using the same fixed-energy proof.

## Current assessment
[Selected decision](#decision-positive-frame-terminal-reviewed)

## Assessment history

### Decision positive-frame-terminal-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:58 |
| status | open |
| reason | Full transitivity of the finite coefficient span makes every old raw Schur functional nonconstant. Two long physical trims and small-support rectangles then recover the original ordinary central determinant at any prescribed real energy. Independent whole-proof review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Arbitrary fixed auxiliary dimension](#statement) | All real symmetric real-input frame pencils, and Hermitian pencils with a transitive set of planar inputs, only second moments and arbitrary size coupling. |
| argument | [Two long physical principal trims](#argument) | Uniform middle input, global channel covariance, true conditional projected volumes, weak clips and the adjacent old product. |
| support | [Finite coefficient algebra](#algebra) | Invertible scalar substitution and full span of positive-length matrix words, implying nonscalar rational row kernels at every energy. |
| support | [Two-panel and rectangle estimates](#panels) | Free and physical singular-count comparison for signed top inverses, and polynomial retained mass after deleting any small set of sites. |
| support | [Full arbitrary-channel terminal](#terminal) | One active coordinate per site, used pure projected observations, sparse simultaneous boxes, signed bottom disturbance and real physical coefficients. |
| support | [Genuine probability transfer](#return) | Fixed-degree true-edge tensors, reverse original-column exposure, regular ratios and full-size probability/whole-dyadic convergence. |
| support | [Traceless full-size example](#example) | Explicit frame lower bound, no rank-one or positive definite real direction, and a full interval within the free spectrum. |
| dependency | [Uniform middle singular estimate](Yin_C_F0187_v3.md#statement) | Arbitrary fixed matrix size, positive complex coefficient frame, finite free log and two-moment profile outside \(O(N^{3/4})\) bottom singular values. |
| dependency | [Physical small-support rectangles](Yin_C_F0194_v17.md#statement) | Simultaneous inverse-square-root rectangular floor, including true atomic variables and arbitrary diagonal. |
| dependency | [Paired projected volumes](Yin_C_F0366_v1.md#statement) | \(q+q\) increase of the retained product using the two actual correlated borders of a principal site. |
| dependency | [Real support projections](Yin_C_F0367_v7.md#support) | Original independent finite-variance blocks, arbitrary shift and positive-mass projected singular directions. |
| dependency | [Simultaneous initial and regular construction](Yin_C_F0376_v15.md#boxes) | Physical true adjoints, maximum-volume bases, vanishing ordered mixed terms and one pure direction per initial site. |
| dependency | [Reverse independent-column evaluation](Yin_C_F0362_v9.md#many-power-original-return) | Dimension loss per level and aggregate matching failure of the original fresh sites. |

### Decision positive-frame-terminal-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:02 |
| status | proved |
| reason | The strictly positive coefficient frame supplies terminal observations at every prescribed real energy, including free spectral points, in arbitrary fixed channel dimension. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original model and scope](#statement) | Real symmetric coefficients and real upper laws with the full frame, or complex Hermitian coefficients with a genuine planar active frame, bare second moments and arbitrary size coupling. |
| argument | [Ordinary comparison](#argument) | Real symmetric coefficients and real upper laws with the full frame, or complex Hermitian coefficients with a genuine planar active frame, bare second moments and arbitrary size coupling. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0389_v1.md#positive-frame-all-energy) | Real symmetric coefficients and real upper laws with the full frame, or complex Hermitian coefficients with a genuine planar active frame, bare second moments and arbitrary size coupling. |
