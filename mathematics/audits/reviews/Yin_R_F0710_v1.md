---
author: Yin
---

# Recovery from observations in one class and the range of the corrections

## Finding

On 2026-12-27T06:51 UTC an isolated agent independent of proof development reviewed the complete [candidate of 2026-12-27T06:47](../../claims/Yin_C_F0706_v1.md#decision-positive-products-candidate) for Yin.
The initial inputs were the fixed candidate, its listed dependencies, the relevant Task scope and the applicable rules.
I consulted the necessary linked definitions and source statements without consulting development notes, prior review findings or author explanations.

**The proof establishes (3) and (4), the operator estimate (6) and the response and reverse-average assertions with the stated restrictions.**
I found no outstanding proof gap in this scope.
This is an intermediate estimate for [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators).
It supplies neither the sublinear nullity hypothesis in the response test nor a convergence or invertibility theorem for the Task.

### The scalar and the rows it generates

Every positive word starting in \(p\) stays in \(\mathscr B\) on right multiplication by any generator.
The same is true of \(e\) by its prescribed expansion, giving \(\mathscr I\subseteq\mathscr B\) and \(\mathscr D\subseteq\mathscr F_p\).
For \(\mathscr B=0\) the selected products vanish.
Otherwise adjoining the silent coordinate extends every positive word by zero, even when the old identity was such a combination.
The new identity has last entry one.
Zero padding preserves the actual equations, scalar readings and forces, including on the bare inverse blocks.

For an auxiliary row of blocks, the transpose of the amplified equation map is right multiplication by \(\mathcal U_s\).
Indeed the coefficient in column \(c\) contributed by row \(a\) is multiplication by \(N_j(U_{s,j})_{ac}\), including the drift with auxiliary identity.
Since \(F_{s,ab}N_{s,0}\) is \(\delta_{ab}I\) minus a combination of \(F_{s,au}N_j\), this multiplication maps \(\mathscr T_s\) rows into \(\mathscr B\) rows and observed rows into \(\mathscr B^1\) rows.
Right multiplication by the inverse returns to the respective row spaces by the terminal block definition.
This proves both dimension equalities, including the single extra output dimension.
All these maps are bounded in list norms by the finite polynomial expansions.
The intertwined substitutions give \(q'\otimes I=M_p(q\otimes I)M_o^{-1}\) in the notation of the scalar extension, hence a bounded right inverse even at a limit.

Reading the identity after the observed inverse block and noise gives \(F_{p,ac}N_j\).
Further inverse blocks and noises append the ordinary generators on the right, in exactly the order defining \(\mathscr B\).
The finite word list surjects coisometrically onto its quotient, and adjoining products with bounded expansions changes the quotient norms by bounded factors.
Thus fixed-dimensional limits retain the spanning and invertibility hypotheses.
This use of the extension needs no left inverse of \(Z_o\).

### One omission and the first recovery

For a fixed balanced order the row sets for the copied tests can be taken from the original classes before omissions, with the entire support removed in each test.
At each fixed stage their lower fractions are positive.
The support size is at most \((2+K_0)m_n\) in the combined test and \((2+K_0)l\) in the second range.
The support parameters and the independent space cost \(O(m_n)+o(n)\) or \(O(l)+o(n)\) real dimensions respectively.
Taking small fixed upper fractions leaves exponential room for the enlarged support counts.
The second range uses the full classes and its upper fraction can stay fixed as the reserved fraction decreases.

If the successive disjoint violations cross \(m_n\), their orders sum to at least \(m_n/K_0\).
One output class retains at least \(m_n/(mK_0)\) distinct large input sites.
Using the final union of **all** supports keeps the tested exterior within every retained witness's exterior.
At each retained large site its own witness contributes variance at least \(1/g\) in a chosen letter for every tested unit direction, since that site's omitted input in this witness is zero.
Independent Gaussian coefficients make all other variance contributions nonnegative.
Consequently the expected truncated energy on each good row is at least a fixed multiple of \(m_n\) and the energy is bounded by \(g(2+K_0)m_n\).
This gives a positive probability of a positive fraction of high energy rows.
Markov's inequality simultaneously makes the exterior squared error small on that scale when the proposed lower constant is small.
The [uniform leakage estimate](../../claims/Yin_C_F0399_v1.md#proof) with tolerance smaller than the detected row fraction and the \(o(n)\) coordinate exceptions then give the contradiction.
One witness suffices in the second range.
Selection in the first range sees only the prescribed information and edges incident to the reserved interval, so masking supplementary columns there preserves the selection.
The summable schedule permits arbitrary coupling across sizes under the stated array hypotheses, also when working under the stipulated conditional law.

After deleting \(T\cup S\cup P_*\), a sufficiently small observed fraction gives \((\dim E+1)v_o<\min_{s\ne o}v_s\) with room uniformly over the possible dimensions.
The noise stack detects the common input and the observation detects the kernel of the extra restriction.
The scalar extension gives the weighted inequality for the rectangular inverse.
For each retained partition only finitely many fixed systems are tested.
The omitted columns and restricted translations fit its free spaces separately by output type.
Dual list evaluation is isometric, so projecting back from the list coordinates costs a bounded factor even with repetitions.
The actual input on the observed copy has extra coordinate \(b_i\), and its outgoing noises use only the ordinary restriction.
The resulting first error is \(O(n^2\Delta)\) modulo the indicated copies of \(U,Z'\) after restriction and inversion of \(Y\).

### Recovering the actual forces

Retaining the first \(e\) in \(e^2\) and expanding the second supplies a final noise after the retained copy even for an empty right word.
Stripping this noise leaves a term of \(\mathscr F_t\) for the class of its last inverse block.
The same argument after expanding \(F_{s,ab}N_{s,0}\) handles the drift in (5).
Thus the unknowns in (5) are all defined on the whole ordinary set although each equation is available only in its terminal class.

For \(r=|R_0|>0\) and \(l=\lceil r/(2m)\rceil\), the larger support in the second range has size at most \(2ml+m_n<(2m+1)l\).
In both ranges the tested rows miss \(S\) and \(R_0\).
Zero extension preserves the order statistic.
The inverse and scaled kernel projection together have squared output Hilbert–Schmidt norm at most \(n\), so fewer than \(l\) input blocks per class can exceed \(\sqrt{n/(c_l l)}\).
Scaling eliminates every nonzero kernel block from the recovered set.
The union loses at most \(m(l-1)<r/2\) sites, including zero losses when \(l=1\).
The inverse norm \(O(n\sqrt{\log n})\) and letter bound \(n^3\) allow \(Cn^6(\Delta+\delta')\) per step.
Only the bounded drift expansion coefficients vary in this iteration.
Reusing one extra vector per equation gives degree \(O(\log n)\) in a fixed number of scalars and the claimed dimension bound by counting monomials.
With the two extra spaces zero, (5) bounds the actual forces on every site of their terminal class, including the sparse sites.

In the operator estimate the rows and force coefficients are fixed as the input varies, as in the cited sparse test.
Each class outside the reserved interval has more than \(k+\dim\mathcal E\) sites eventually.
The maximal minor gives the stated stretch on \(k+1\) coordinates there, and a single input group on those coordinates intersects the good subspace nontrivially.
For a unit vector in this intersection the force term in (2) vanishes modulo the allowed spaces.
Testing (4) at \(T'p_s\) reads the actual coefficient since \(p_s q_{\alpha\beta,s}=q_{\alpha\beta,s}\).
This includes the bare observed blocks.
Summing the fixed number of groups then permits \(S=\varnothing\) in (3) for general inputs.

### What can be corrected

In \(\mathscr D\) expand the first copy of \(e^2\) and retain the second.
The leading factor has the form \(F_{p,ab}N_i\) with \(i>0\).
The block identity
\[
 N_{p,0}F_{p,ab}N_i
 =\delta_{ab}N_i-\sum_{j>0,c}(U_{p,j})_{ac}N_jF_{p,cb}N_i
\]
shows directly that the remaining product after each leading noise stays in \(\mathscr D\).
The argument uses the restriction on the words to the left of \(e\).
It gives no corresponding drift inclusion for other classes.

Orthogonal projection onto \((\mathcal E|_{O_p})^\perp\) has stretch at least \(1/2\) on the supported vectors.
Removing the exceptional support after this estimate and using the polynomial source stretch gives the fixed-row bound.
If the maximum on the coefficient images is positive, a noise image attains a fixed fraction of it.
Readings below \(e^{-2\log^3 n}\) times this maximum on a fixed positive fraction of sites in \(p\) would contradict that bound since \(\sqrt n\exp(C\log^2 n-2\log^3 n)\to0\).
The zero maximum imposes no restriction.
The resulting count allows selection of cross columns in \(p\) after avoiding all selected sites and their additional supports.

All corrections are at centers of class \(p\).
Off the diagonal only common noises act, and the sole drift on a changed column is \(N_{p,0}\).
Hence every change disappears from the complementary equations and retains the listed scalar precision after projection.
All classes contribute to the old variables, so the surjection onto the \(D-r\) complementary equations per retained row gives rank at least \((D-r)|I_0|-D(|T|+|J_1|)-o(n)\) by the full nullity hypothesis in the notation of the elimination count.
Separate translation copies cost \(o(n)\) parameters with fixed \(m\), and the new drifts contribute only a fixed number.
The saving per selected site remains \(b-d^2+1-s_0-m_0-s_1\ge1\).
The interpolation degree and then the cross fraction can therefore be chosen in the original order, giving the listed and bounded expression costs.
With the prescribed disjoint cuts, old records and positive eligibility and degree fractions, each selected center costs at most \(n^2 C (n b_n)^{-1}(b_n/n)=C\) after averaging the distinct present marks.
No fresh edge is conditioned on a successful selection.
This verifies the reverse average with weight \(1/n\) and its area consequence before sections.

### Source scope

I checked [Stacks Project, Lemma 10.31.3](../../literature/pdf/The26b/00FM--20261101.html#00FO) for the polynomial ring in finitely many scalar entries over \(\mathbb C\), and [BCH24, (4.8)](../../literature/pdf/BCH24--arxiv-v2.pdf#page=9) for the copied tests.
In the latter each entry and its conjugate together form one transformed complex summand, with independence across the rectangle positions and letters.
Both source statements apply.
I found no missing source input in the extension.
I used the cited fixed mathematical results at the scopes below without a fresh proof audit of their entire dependency chains or the original external theorems.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0706_v1.md#statement) | Complete hypotheses, bounded products, simultaneous estimates and applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0706_v1.md#argument) | Whole proof including both applications and the reverse average. |
| [Finding](#finding) | [Preparation](../../claims/Yin_C_F0706_v1.md#preparation) | Common omissions, both exterior ranges and schedule. |
| [Finding](#finding) | [Lists](../../claims/Yin_C_F0706_v1.md#lists) | Positive words, selector products and silent padding. |
| [Finding](#finding) | [Extension](../../claims/Yin_C_F0706_v1.md#compact) | Inverses, quotient norms, restrictions and spanning at limits. |
| [Finding](#finding) | [First recovery](../../claims/Yin_C_F0706_v1.md#first) | Scalar observation, residual spaces and uniform finite tests. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0706_v1.md#iteration) | Terminal-class equations, losses and recovery of actual forces. |
| [Finding](#finding) | [Operator](../../claims/Yin_C_F0706_v1.md#operator) | Sparse tests by input group and class, including bare blocks. |
| [Finding](#finding) | [Responses](../../claims/Yin_C_F0706_v1.md#responses) | Restricted corrections, interpolation, distribution and area version. |
| [Finding](#finding) | [Task](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Axis B context only. |
| [Finding](#finding) | [Class equations](../../claims/Yin_C_F0702_v1.md#statement) | Equation (1) and bounded substitutions without the identities (2). |
| [Finding](#finding) | [Products](../../claims/Yin_C_F0695_v1.md#statement) | Fixed expression bounds and conventions for observations. |
| [Finding](#finding) | [Site data](../../claims/Yin_C_F0680_v1.md#statement) | Arrays, initial omissions, translations and auxiliary information. |
| [Finding](#finding) | [Exterior bounds](../../claims/Yin_C_F0419_v1.md#exterior) | Combining violations and testing one large support. |
| [Finding](#finding) | [Copied rows](../../claims/Yin_C_F0419_v1.md#direction) | Truncated energy and uniform counts on positive fractions. |
| [Finding](#finding) | [Schedule](../../claims/Yin_C_F0545_v1.md#sites) | Summability, exposure and switching constants. |
| [Finding](#finding) | [Word lists](../../claims/Yin_C_F0688_v1.md#words) | Polynomial modules and uniform bounded expansions. |
| [Finding](#finding) | [Extra scalar](../../claims/Yin_C_F0704_v1.md#statement) | All numerical hypotheses, finite systems, weighted gain and uniform left inverses used here. |
| [Finding](#finding) | [Rectangular inverse](../../claims/Yin_C_F0700_v1.md#statement) | Conditions (1)–(3), inverse (5), free subspaces (6) and simultaneous scope. |
| [Finding](#finding) | [Class transfer](../../claims/Yin_C_F0702_v1.md#first) | Retained partition, omitted columns and channel copies. |
| [Finding](#finding) | [Noise identities](../../claims/Yin_C_F0695_v1.md#lists) | First and last noise expansions through an idempotent. |
| [Finding](#finding) | [Exterior inverse](../../claims/Yin_C_F0680_v1.md#exterior) | Inverse rows, projection and iterative error. |
| [Finding](#finding) | [Dimension](../../claims/Yin_C_F0693_v2.md#array) | Counting monomials of bounded logarithmic degree. |
| [Finding](#finding) | [Sparse test](../../claims/Yin_C_F0695_v1.md#operator) | Fixed rows and coefficients, maximal minor and support removal. |
| [Finding](#finding) | [Identity hypotheses](../../claims/Yin_C_F0696_v1.md#statement) | Support, old data, nullity, axes and costs. |
| [Finding](#finding) | [Drive](../../claims/Yin_C_F0695_v1.md#drives) | Supported forces, least stretch and directional test. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_F0696_v1.md#correction) | Directional count and exact change along one target. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0696_v1.md#rectangle) | Selection, containment and complementary equations. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0696_v1.md#count) | Old rank, parameter saving and degree bounds. |
| [Finding](#finding) | [Drifts](../../claims/Yin_C_F0702_v1.md#response) | Fixed number of extra common parameters. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0696_v1.md#interpolation) | Rank gap, precision and order of choices. |
| [Finding](#finding) | [Reverse average](../../claims/Yin_C_F0696_v1.md#reverse) | Actual member, distinct marks, uniformity and area. |
