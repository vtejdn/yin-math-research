---
author: Yin
---
# Full graph ranks and holomorphic reconstruction for free R-diagonal families

## Finding

At 2026-12-29T15:34 UTC I found that [E10](../../claims/Yin_C_E0010_v1.md#statement) and [E11](../../claims/Yin_C_E0011_v1.md#statement) establish alternative 1(d) of [E0003](../../tasks/Yin_T_E0003_v1.md#contract).
The same ordinary graph rank that detects the strict finite-rank boundary bounds each shifted Hankel rank of the actual output.
This gives simultaneous sharp costs and bounded scalar reconstruction on the positive-word space of every finite free family of nonzero bounded R-diagonal elements, including the multivariable identically distributed case of [F0009](../../tasks/Yin_T_F0009_v1.md#contract).
When the shifted ranks are finite, the exact costs concern the holomorphic output or, for a general square-integrable input, its positive projection.

I reviewed the complete chain for Yin in a separate agent context without a role in development or repair.
I received the task, fixed locators, applicable rules and review scope without development discussion or author defenses.
I checked the contracts, statements, proofs and necessary mathematical passages before consulting the selected decisions and earlier formal findings.
I used the following Git blobs for the mathematical inputs.

| Input | Git blob |
| --- | --- |
| E0003 | `d066b5fd3586aaf939fa828160e7105bd2741b6e` |
| E11 | `0888e535a49b66ccfe11a7b8962cb8e461642433` |
| E10 | `987774357e9ecb30d54b9574cc851a1c6f13a142` |
| F0009 | `01ae228cfb0b4be60d57ea22f03a680fd50facb4` |

### Observed solutions and domains

For \(W=\ker F\) the induced map from \(W\) to \(H^m/EH^m\) sends \(x\) to \(JD^{(q)}x+EH^m\).
Its kernel contains that of \(FD^{(q)}|_W\), and \(JD^{(q)}=D^{(m)}J\).
This gives E10 (1) on \(JW\), including the sign change for the commutator there.
A finite-dimensional image is closed, so a bounded \(D\) gives the bound on \(\overline{JW}\).
Pairing with the specified perpendicular vectors factors through the quotient.
The vertical subspace injects into a graph quotient by uniqueness of the output.
For a bounded \(T\) the quotient is identified by \((x,y)\mapsto y-Tx\), giving precisely E10 (3) after the graph input identification.
Both identifications and their inverses are bounded in this case.
For an unbounded observer the argument uses actual lifts in the invariant test space and requires convergence of the visible inputs and their observer images together for the stated extension.
The bounded graph calculation with this observer requires both \(x\) and \(Tx\) in the respective diagonal domains.

I checked the [regular elimination](../../claims/Yin_C_E0007_v1.md#regularity-and-exact-linear-elimination) against [R7](Yin_R_E0007_v1.md#finding).
The projection of the closed visible solution is the left support of \(J(I-F^\dagger F)\), also giving the exact affiliated image by the inverse on supports.
The column with entries \(v=(I+T^*T)^{-1/2}\) and \(Tv\) is isometric, and spectral calculus gives \(\operatorname{ran}v=\operatorname{dom}T\).
In the affiliated ring \(v\) is a unit.
Thus composing or adding the algebraic graphs and interchanging coordinates of an invertible graph produces the correct closed observations even for unbounded intermediate operators.
The two kernel tests give opposite inclusions, and the equations for \(T^\dagger\) require row support and the correct component in the image.
Orthogonalizing columns, including zero residuals, gives the matrix operations in the scalar regular ring.
Each charged row contributes at most its commutator rank.
An actual inversion adds no copies, whereas the relative inverse uses three, giving \(3^d k_0N\) with separate applications counted.
This compares presentation costs without asserting a minimum inversion depth.

### Ordinary ranks and the two traces

The product and exterior ranks follow by lifting independent range vectors and, for finite rank, expanding in a basis.
This also detects infinite ranks on arbitrarily large finite sets and gives zero when a tensor factor vanishes.
The ordinary trace of \(Ee^{(m)}E\) equals the summed tracial dimension by the vacuum insertion \(J_0\).
This compression need not be a projection.
The image of \(J_0^*E\) is the support of \(C=J_0^*EJ_0\), while \((I-E)J_0\) kills exactly its one-eigenspace.
Their composition counts the interior eigenvalues.
Nonintegral trace forces at least one.
For \(C\oplus(I-C)\) the counts of positive and unit eigenvalues are \(m+f\) and \(m-f\).
In the tensor product of these positive contractions an eigenvalue is one exactly when all its factors are one.
The resulting difference of powers is increasing in \(f\), verifying E10 (4)–(5) also at both endpoints.

For the boundary, projecting onto \(P^\perp\) gives \(l\) dimensions.
On \(Q^\perp\) the range lies in \(P\) and the adjoint of the restriction is \(-(I-Q)\sum_s D_s^*T_s^*\), contributing \(h\) more.
The reverse bound in (6) uses a common input and the sum of the graph quotient outputs.
It holds for every representative, with only the boundary itself fixed by adding a cycle.
For a single nonzero finite-rank input, vanishing of either \(l\) or \(h\) would force a finite-dimensional nonzero invariant space and hence an eigenvector of \(D\) or \(D^*\).
Rank one attains equality in (7).
For the [circle kernel](../../ledger/Yin_L_A0168_v1.md#schwartz-rank-one-boundary), disjoint closed supports make the quotient by \(z-z'\) smooth.
Its commutator cancels the denominator and has rank one.
Rapid decay of the Fourier row norms gives trace-norm convergence of the finite truncations and singular values decaying faster than every power.
Thus on the same multiplier without eigenvectors the relaxed input gives \(1<2^r\) at every order.

### Group tests and gapless systems

On the free group the terminal cut changes only at the two indicated one-step crossings.
The semicircle projection gives nonzero Cauchy minors of all sizes on odd columns and even rows by distinct poles and the numerator degree bound.
The commutator blocks relative to the projection are adjoints up to sign, so its displacement is infinite.
The infinite conjugacy classes give scalar center and the infinite-dimensional finite factor is diffuse.
For one label the distance in [R1310](Yin_R_A1310_v1.md#finding) is \(1/2\) at both allowed integers, consistent with the annihilator of the finite-rank boundaries being the translation commutant.
The displacement itself violates finiteness without the presentation hypothesis.

In the alternating pencil on \(\mathbb Z^3\times H\), the minors give rank two off the common null set and the kernel line is generated by \(x\).
The coordinates span three dimensions on any conull set, so neither the projected line nor its complement has a constant nonzero vector annihilated almost everywhere.
This gives \(t=1,\ f=3\) and vacuum contribution \(6^r\).
By (1) the other displacement is finite whenever the observer has finite-rank commutators with the letters of the pencil.
The derivative rows are finite sums of separated square-integrable factors and their boundary vanishes by \((x-y)\cdot(x\times y)=0\).
For the actual projections at \(\alpha=\beta=0\) the strict alternative at \(p=q=3\) in [R2203](Yin_R_A2203_v1.md#finding) fails, excluding bounded-factor fillings.
No filling is used in E10.
For the free row \([1,a,b]\), \(AA^*=3I\) gives kernel trace two.
I checked the integer example of [R1863](Yin_R_A1863_v1.md#finding) including the edge lift, expansion by contracting the identity matching in the forest and the infinite support of the translated Green function difference.
The least Hilbert–Schmidt norm lift has infinite ordinary rank despite a rank-one lift of the same diagonal.
Neither the least norm lift nor a single diagonal replaces a witness.

For right group multiplication the regular trace gives the two Haar identities and unit singular values on the two vacuum commutator blocks.
Infinite cyclic orbits rule out eigenvectors.
In [R788](Yin_R_A0788_v1.md#finding) the substituted trace is faithful by orthogonality of the group components, with a nonzero moment on a nonidentity free word.
Faithfulness gives \(0<|\sigma(g)|<1\) at such a word.
The squared Hilbert–Schmidt norm becomes \(2(1-|\sigma(g)|^2)\), and \(\sigma(g)^2\ne\sigma(g)\) rules out product-trace preservation of the diagonal.

I checked the positive lamp scalar against the [two-run finding](Yin_R_A0176_v1.md#two-run-kernel).
Under periodic evaluation the signed currents give a nonzero distinguished kernel entry precisely at equal run lengths.
A rational numerator would have bounded array rank by the finite boundary minors, contradicting this diagonal pattern.
In E10 the support products of the relative inverse are \(I-p\), and the chosen \(s=t\) are affiliated units with \(sa^\dagger\) bounded.
The two differences therefore give exactly \(s\otimes pt-sp\otimes t\), nonzero since \(p\) is nonscalar.
Traciality gives \(xg\otimes y-x\otimes gy\) for the right commutator with \(x e y\).
Word telescoping including inverses therefore has the sign of [C131 (1)](../../claims/Yin_C_A0131_v4.md#statement) and preserves strict finite rank.
A nonzero component has a nonzero compression of its output to at least one lamp eigenspace.
The corresponding \(BB^*\) commutes with the involution.
This violates the second part of (8) on a test formed from the actual witnesses, while the distorted trace violates the first.

### Two cuts and the actual graph

The terminal projection \(\Pi_i\) commutes with the left base action, including disappearance of an initial base block.
A left positive cyclic generator changes the terminal test only by sending \(U_i^{-1}\) to the vacuum when its label is \(i\).
Composition on the right of this operator identity with left \(h_i\) gives the bra \(x_i^*\Omega\), proving E11 (5).
Adjoints preserve the commutator ranks.
The positive words are retained, and every term of \(x_{iv}^*\) ends in a negative \(i\)-block because negative powers can coalesce without cancellation.

For the initial projection \(P\), \(x_iPH\subset PH\).
The centered part of \(h_i^*h_i\) sends \(PH\) into words beginning with a base block, while \(U_i^*U_j h_jPH\) consists of vectors supported on words beginning with a negative power for \(i\ne j\).
On \(QH\), \(U_j^*\) gives words beginning with a negative power.
After insertion of a centered base letter, left multiplication by \(U_i\) gives words beginning with a positive power.
Only equal labels and the scalar part of \(h_i h_i^*\) return to \(QH\), with coefficient one.
These are both identities in (6) even for a common singular modulus.
The single-letter vectors are orthonormal by the normalized moduli and freeness of the cyclic factors from each other and the base.
They are perpendicular to every \(x_j PH\) since \(x_j^*x_i\Omega\in QH\).
Removing equal initial letters now proves orthonormality at all lengths, with adjoint words orthonormal by the trace.

Each column \(e_j x_{iv}^*\Omega\) has bounded entries and hence belongs to the domain of the matrix with \(L^2\) entries.
The tested graph vectors are vertical after applying \(\Pi_i\).
Cycling bounded factors in the trace gives the entry \((\alpha_{uiv})_{lj}\), with that order, against \(e_l x_u\Omega\).
Thus all finite Hankel minors factor through the image in the graph quotient.
The upper bound follows from E10 for every presentation, including extra hidden variables and free left base coefficients.

For the converse equality on \(H_+\), right spectral truncation of the input column gives convergence of both it and its output in \(L^2\).
A vector perpendicular to the graph on the reduced algebra yields normal linear functionals on the input entries since each coefficient belongs to \(L^2+L^2L^2\subset L^1\).
Ultraweak density therefore gives the stated graph core.
It is preserved by the cut.
On this core the degree truncations in (8) converge on both bounded input columns.
The finite set of cyclic exponent sums permits only finitely many suffix columns for a fixed input, and Bessel summability gives convergence of each column.
Finite column independence is detected on finitely many rows by finite-dimensional kernel intersection.
For finite \(r_i\) the resulting vertical image lies in a fixed \(r_i\)-dimensional space modulo the graph, closed in the quotient.
Graph density now suffices without assuming full domain invariance.
Infinite rank already follows from the lower tests, separately for each letter.

### Norm convergence, reconstruction and cost

In the triangular decomposition, (6) gives two families \((V_i)\) and \((W_i)\) of isometries with mutually orthogonal ranges within each family.
In a word the lower product reverses its index order when adjointed.
At each off-diagonal position the outer row and column are contractions and the middle matrix norm is bounded by the Euclidean norm of its block norms.
Cauchy–Schwarz in the letter gives \(C_*\|\beta\|_2\) per position.
This proves (9), including degree zero, without assuming independent base coefficients.

The full Hankel matrix adds only the finitely many empty-suffix columns to the shifted matrices.
On its column span \(V\), \(A_i\) sends suffix \(v\) to \(iv\), so \(A_w f(u)=f(uw)\) and \(A_iV\) is exactly the \(i\)-column span.
A representation conversely factors all finite Hankel matrices through the state space.
The zero space needs no letter.
For nonzero \(V\), splitting off a suffix of length \(l\) counts each word of length at least \(l\) exactly once in the squared norm sum.
The tails tend uniformly to zero by summing over a finite orthonormal basis.
Submultiplicativity gives exponential decay, also for the sum of squared Hilbert–Schmidt norms of the state products.
Applying (9) entrywise makes \(\sum_l\|T^l\|\) finite with exponential tails.
The resulting resolvent represents the actual \(L^2\) projection because the positive words are an orthonormal basis of their closed span.

Every leading principal compression of \(I-T^k\) is invertible in the unital norm algebra for sufficiently large \(k\).
Invertibility of consecutive blocks makes each scalar Schur pivot invertible in that algebra.
All entries of the inverse therefore use bounded scalar inversions, and the finite geometric factor yields (11).
The factorizations of \(A_i\) through \(r_i\) coordinates realize the graph with precisely those letter counts because \(I-T\) is invertible.
The bound against the larger presentation class proves simultaneous optimality in both stated classes.
This is a cost for linear presentations, distinct from the number of symbols in an expanded scalar inverse expression.
For general \(F\) this attainment concerns \(\pi_+F\).
Indeed \(F=U_i^*\) with \(h_i=1\) has all positive coefficients zero but nonzero \(i\)-displacement.

The projected regular input has finite ranks by elimination.
The reconstructed positive output lies in bounded scalar closure, which embeds in affiliated scalar closure, itself contained in regular closure.
Positive vectors are fixed by the projection.
Together with the finite-rank reconstruction this proves both directions of (2) also for rectangular matrices.
The free positive-factor realization preserves each prescribed star law even with a kernel, and the disjoint freely independent pairs give the joint law.
Trace faithfulness identifies the generated von Neumann algebras by the polynomial vector isometry.
Normal trace-preserving inclusions preserve and detect both supports and the spectral bounds for bounded inverses.
They transport the affiliated operations by spectral truncation and continuity in measure.
The presentations using only original letters, the coefficients and the scalar synthesis thus transfer in the required directions.
Nonzero scalar rescaling changes no letter count.

### Sharpness and limits of the dual tests

For the resolvent of a word of length \(l\), the cross entries between different positions of one letter have lengths in \((0,2l)\) unequal to \(l\).
The diagonal entries are \(\lambda\), so the lower ranks sum to \(l\) and are attained by the graph equation.
For a nonconstant scalar holomorphic output the graph has trace one and a kernel vector of its vacuum compression would give a scalar relation between the identity and the output.
Both eigenvalues are therefore interior, giving the extra \(4^s\).
For the exponential the factorially rescaled shifted columns have distinct polynomial degrees.
The commutator has infinite rank despite factorial norm approximation by rank at most \(l\) at degree \(l\).
Bounded graph identifications preserve all the stated Schatten memberships.
Positive inputs alone miss the defect.

The word “normalized” in the bounded dual example can refer only to the displayed commutator.
Left multiplication commutes with \(R_{x_i^{-1}}\), and the pairing in (5) becomes \(\tau(x_i\xi x_i^{-1})=\tau(\xi)\), giving the stated sign and vacuum projection.
Compression to the reducing cyclic space preserves this identity.
The displayed \(D_i\) does **not** annihilate the vacuum.
Already for \(h_i=1\) one has \(D_i\Omega=U_i^{-1}\Omega\).
No zero vacuum value as in the separate factor normalization of F19 is required by E0003 or used in the theorem.

I checked the following boundaries against the indicated independent findings.
In [F84](Yin_R_F0084_v1.md#fresh-c84-whole) the atom may have any positive mass below one and the omitted-atom defect on the interval has rank one, yet a fraction vanishing on the interval has zero numerator.
The full graph test makes no inference from this restriction.
In [F103](Yin_R_F0113_v1.md#current-isolated-finding) the raw recurrence for \(0<|q|<1\) would move a largest finite pole to a larger modulus and a polynomial solution fails by degree.
The Wick basis lacks the multiplication rule used in (7).
In [F19](Yin_R_F0065_v1.md#fresh-c19-whole) the inverse before rescaling has squared norm \(140\int_0^1t(1-t)^3\,dt=7\) and is unbounded.
Its bounded truncations on the modulus side end in the negative cyclic block, so its positive projection is zero also after adjoining free copies.
None of these examples gives an unrestricted boundedness conclusion.

### Source coverage and completion

I checked [NS06, Proposition 15.13](../../literature/pdf/NS06.pdf#page=263), printed pp. 246–247 of the 434-page copy, including the free positive-factor construction.
I accept the tracial distributional realization at that scope without re-auditing the underlying cumulant results.
The injective polar statement on the next page is unnecessary.
I checked [Miy22, Lemma 3.8](../../literature/pdf/Miy22.pdf#page=16) on p. 16 and the scalar elimination above in the actual unital Banach algebra.
The lemma is cited there from another source whose proof I did not use.
The finite-trace measure topology is used at the established [FK86 scope](../literature/FK86/Yin_U001.md#measure-topology-interface).
I found no unresolved source premise.

The [earlier graph review](Yin_R_E0010_v1.md#finding) covers E10 alone.
I compared its inspected blob with the current one and likewise checked R7 against E7.
In both cases the differences concern assessment selection and addition of the reviewed decision.
I checked the selected prior findings and their bindings at the uses above, retaining their external source limits.
The one-letter and recognizable-series comparisons leave open the actual multivariable implication proved here.
The formal series conventions and the stronger equal-law homogeneous estimate do not supply that implication.

The base inequalities require no lattice, coproduct or automatic adjunction of letters.
They apply to bounded operators and to the specified domain tests, with presentation relations and cycle cancellation retained where appropriate.
The strict failures on the circle and in the diffuse factor concern the same rank used for lower bounds and reconstruction.
The group calibration is a necessary test only.
No exclusion of rank-one sums for general tuples, integrality, bounded filling or complete deletion is inferred.
The unconditional passage from affiliated rational positive-word outputs to finite residuals, norm evaluation and bounded scalar inversion resolves the designated F0009 question for all finite free nonzero bounded R-diagonal families.
This meets the non-collapse requirement and the entire positive alternative 1(d).
Analytic transport, unrestricted R-diagonal boundedness and completion of the whole F0009 programme are outside this conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [E0003 contract](../../tasks/Yin_T_E0003_v1.md#contract) | The full original question, gates, exclusions and completion alternatives, with the positive conclusion under 1(d). |
| [Finding](#finding) | [F0009 contract](../../tasks/Yin_T_F0009_v1.md#contract) | Both properties, the positive-word question, its prior limits and the distinction from whole-programme completion. |
| [Finding](#finding) | [E11 statement](../../claims/Yin_C_E0011_v1.md#statement) | All scalar and rectangular hypotheses, conclusions (1)–(4) and cost quantifiers. |
| [Finding](#finding) | [E11 argument](../../claims/Yin_C_E0011_v1.md#argument) | Full proof (5)–(11), domains, transfer, sharpness and examples with the stated dual convention. |
| [Finding](#finding) | [E11 candidate](../../claims/Yin_C_E0011_v1.md#decision-initial) | Fixed candidate and direct input selection. |
| [Finding](#finding) | [E10 statement](../../claims/Yin_C_E0010_v1.md#statement) | All estimates (1)–(8), rank conventions and domain qualifications. |
| [Finding](#finding) | [E10 argument](../../claims/Yin_C_E0010_v1.md#argument) | Whole proof including elimination, two traces, strict counterexamples and group applications. |
| [Finding](#finding) | [E10](../../claims/Yin_C_E0010_v1.md#decision-reviewed-graph-displacement) | All six inputs, observed graph and vertical quotient bounds, tensor and boundary comparisons. |
| [Finding](#finding) | [E7](../../claims/Yin_C_E0007_v1.md#decision-reviewed-support-interval) | Normal inclusions, affiliated and regular operations, exact projected modules and relative inverses. |
| [Finding](#finding) | [E7 elimination](../../claims/Yin_C_E0007_v1.md#regularity-and-exact-linear-elimination) | Projection formulas and the two hidden-variable equations. |
| [Finding](#finding) | [NS06](../literature/NS06/Yin_U001.md#ns06-u001) | Proposition 15.13 and the distributional positive-factor realization with possible kernel. |
| [Finding](#finding) | [Miy22](../literature/Miy22/Yin_U005.md#miy22-u005) | Lemma 3.8 on norm-decaying matrix powers and bounded scalar division. |
| [Finding](#finding) | [Miy22 elimination](../literature/Miy22/Yin_U005.md#lemma-38-why-scalar-division-closure-suffices) | All leading blocks, pivots and the final geometric factor. |
| [Finding](#finding) | [F84](../../claims/Yin_C_F0084_v1.md#decision-isolated-whole-review-2026-10-22) | The positive-trace omission and its nonrational atom. |
| [Finding](#finding) | [F103](../../claims/Yin_C_F0103_v1.md#decision-isolated-current-review-20261022) | Actual raw one-mode coefficients for nonzero signed deformation. |
| [Finding](#finding) | [F19](../../claims/Yin_C_F0019_v1.md#decision-isolated-whole-review-2026-10-22) | Unbounded inverse, squared norm seven before rescaling and negative degree. |
| [Finding](#finding) | [C1355](../../claims/Yin_C_A1355_v1.md#decision-reviewed-local-correction) | One-label factor distance (2) at ranks zero and one. |
| [Finding](#finding) | [C2238](../../claims/Yin_C_A2238_v1.md#decision-reviewed-skew-thresholds) | Integer skew kernel, actual derivative cycles and failure at the mixed exponent endpoint three. |
| [Finding](#finding) | [C1899](../../claims/Yin_C_A1899_v1.md#decision-reviewed-diagonal-lifts) | Integer free group example and strict rank separation at a fixed point difference. |
| [Finding](#finding) | [C834](../../claims/Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | Torsion-free amalgam, faithfulness and the distorted moment. |
| [Finding](#finding) | [C173](../../claims/Yin_C_A0173_v1.md#decision-two-run-kernel) | Positive integral scalar and the binary lamp kernel outside division closure. |
| [Finding](#finding) | [L168](../../ledger/Yin_L_A0168_v1.md#schwartz-rank-one-boundary) | Disjoint supports and smooth rank-one commutator on the circle. |
| [Finding](#finding) | [C131 v4](../../claims/Yin_C_A0131_v4.md#statement) | Fractions and the right-commutator sign of (1). |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Rational realization used for the periodic lamp argument. |
| [Finding](#finding) | [C138](../../claims/Yin_C_A0138_v1.md#evaluation-of-rational-expressions) | Preservation of defined rational operations in the periodic specialization. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#statement) | Free pair injection, inversion symmetry and nonzero alternating moment used in C834. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite-tracial continuity of measure operations. |
| [Finding](#finding) | [MS23](../literature/MS23/Yin_U006.md#ms23-u006) | Raw one-mode recursion used in F103. |
| [Finding](#finding) | [F15](../../claims/Yin_C_F0015_v1.md#yin_c_f0015) | Right residual orientation only. |
| [Finding](#finding) | [BR10](../literature/BR10/Yin_U002.md#formal-hankel-rank) | Formal Hankel convention and algebraic rank. |
| [Finding](#finding) | [F17](../../claims/Yin_C_F0017_v1.md#statement) | Prior recognizable-series hypotheses for equal laws. |
| [Finding](#finding) | [F21](../../claims/Yin_C_F0021_v1.md#statement) | Prior one-letter holomorphic theorem. |
| [Finding](#finding) | [KS07](../literature/KS07/Yin_U001.md#ks07-u001) | The stronger equal-law estimate as a comparison only. |
| [Finding](#finding) | [LR13](../../literature/pdf/LR13--arxiv-v1.pdf#page=6) | Theorem 3.1 on formal free group series as a comparison only. |
| [Finding](#finding) | [F107](../../claims/Yin_C_F0107_v1.md#2-a-rational-l2-element-has-a-bounded-finite-rank-core-commutator) | Polynomial-domain comparison only. |
| [Finding](#finding) | [R10](Yin_R_E0010_v1.md#finding) | Reviewed E10 mathematics and six dependency uses before the present application. |
| [Finding](#finding) | [R7](Yin_R_E0007_v1.md#finding) | Affiliated graph elimination and compatibility with inclusions. |
| [Finding](#finding) | [R1310](Yin_R_A1310_v1.md#finding) | Projection comparison and trace distance. |
| [Finding](#finding) | [R2203](Yin_R_A2203_v1.md#finding) | Actual projected skew rows at the critical exponent. |
| [Finding](#finding) | [R1863](Yin_R_A1863_v1.md#finding) | Rank-one and least norm lifts of the same diagonal. |
| [Finding](#finding) | [R788](Yin_R_A0788_v1.md#finding) | Injectivity and nonregularity of the substituted pair on the amalgam. |
| [Finding](#finding) | [R176](Yin_R_A0176_v1.md#two-run-kernel) | The binary lamplighter kernel obstruction. |
| [Finding](#finding) | [R65](Yin_R_F0065_v1.md#fresh-c19-whole) | The independently checked inverse and its positive-space exclusion. |
| [Finding](#finding) | [R84](Yin_R_F0084_v1.md#fresh-c84-whole) | The independent proper-module counterexample finding. |
| [Finding](#finding) | [R113](Yin_R_F0113_v1.md#current-isolated-finding) | The independent raw coefficient obstruction only. |
