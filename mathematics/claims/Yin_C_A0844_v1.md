---
author: Yin
---

# A spectral model from one matrix logarithm and the geometry of its solution spaces

For [A0009](../tasks/Yin_T_A0009_v1.md#contract) start with a single real germ on matrix pencils.
At a nonsingular point one differentiates an inverse.
At a singular point the corresponding object is a linear relation, with an input kernel, an output obstruction and a metric on each projected space of solutions.
We show how the same germ gives their joint laws, the dimension and rational charts at rank points, and the differential of a presentation.
This develops [L110 v6](../ledger/Yin_L_A0110_v6.md#intrinsic-sylvester-kvv-architecture) with an explicit distinction between the topology of ranks and the topology of rational germs.

## Statement

Let \(\mathcal A\) be a unital \(*\)-algebra generated as a \(*\)-algebra by a finite marked tuple \(X=(x_1,\ldots,x_n)\) of bounded elements in a finite von Neumann algebra \((\mathcal M,\tau)\) with faithful normal tracial state.
We do not require \(\mathcal M=W^*(X)\).
Use the affine pencils and summed matrix trace \(\mathrm t_k=\operatorname{Tr}_k\otimes\tau\) of [the contract](../tasks/Yin_T_A0009_v1.md#contract).
Consider the following data at all square matrix sizes, as real Taylor germs at \(\Lambda=0\).
\[
      \mathscr L_k(\Lambda)
        =\tfrac12\mathrm t_k\log(I_k+L_X(\Lambda)^* L_X(\Lambda)),
 \qquad L_X(\Lambda)=A_0\otimes1+\sum_{j=1}^n A_j\otimes x_j .        \tag{1}
\]
The three [coefficient conditions below](#which-germs-occur) are necessary and sufficient for an abstract family of real formal series to arise this way.
With prescribed relations they also test exactly whether the represented algebra is the specified quotient.
No independent input of the ranks, a division model or a completed regular envelope is necessary.

**Definition of the spectral data.**
Starting from an admissible family (1), use the reconstructed marked tracial algebra and its generated von Neumann algebra.
Associate to a finite system \(Sz=0,\ y=Cz\) the function
\[
           \rho\longmapsto
           \rho\binom{S}{C}-\rho(S)                                \tag{2}
\]
on normalized Sylvester ranks.
At the tracial point keep the logarithmic volumes of the projected solution spaces with joint constant matrix metrics on amplifications.
Precisely these are the limits (1) of [C837](Yin_C_A0837_v1.md#projecting-a-solution-space).
Use the [rational charts](#ranks-and-rational-charts) on the same rank space and the [upper triangular and normal evaluations](#the-differential-of-a-presentation) on these systems.
The volumes across all systems are equivalent to (1).
The comparison is an identification of the marked law and the structures determined by it, not of arbitrary ambient algebras.

This model has the following properties.

1. It satisfies [A1 and A2](#symmetries-and-the-commutative-case), including metric transport and the positive-singular-value integral.
   For a given algebra with variable tracial realizations, the underlying solution dimension functions (2) are continuous affine on its compact rank space.
   For a tracial realization, each is exactly the dimension of that solution space and the radial derivative of its metric volume.
2. It satisfies [A3](#ranks-and-rational-charts) and [A4](#residues-and-normal-variations).
   At a tracial rank the rational fiber is the affiliated rational closure and equals the scalar division closure, without any conclusion that it is a division ring.
   At arbitrary ranks the integer-valued points are exactly the epic division points and are extreme.
   The rational formulas give a sheaf in the explicitly refined topology below.
   In the ordinary rank topology one must allow closed domains of full pivots.
3. It satisfies [A5](#the-differential-of-a-presentation), with both the one-sided and two-sided actions.
   The normal variations give the full represented conormal operator, including the distinction between its adjoint on finite ranks and closure in a Hilbert space.
4. It satisfies [A6](#passing-between-algebras), with the canonical mixed trace rules for extension and reduced gluing.
   In an arbitrary tracial realization over a graph the actual mixed law remains part of the marked data.
   The precise limits, algebraic image qualification and tests distinguishing the canonical rules are included below.
5. The [free and coupled examples](#free-and-coupled-examples) include recovery of free-field rank on the free algebra, free Haar and semicircular laws, and equations in which the marked operators are both nonnormal.
   The [test on a finitely presented torsion-free amalgam](#exact-and-bounded-observations) separates full and exact nonlinear observations from the two classes of bounded or finite observations specified there.
   These conclusions about separation apply to any admissible framework using the same observations.

## Argument

### Which germs occur

Let \(F\) be the free associative algebra on \(x_j,x_j^*\) with the indicated involution.
For a family of candidate real formal series in the matrix coefficients and their conjugates use the following conditions.

* Read off numbers \(m(w)\) for words by the cyclic coefficient rule in [C832](Yin_C_A0832_v1.md#finite-coefficients-at-the-zero-pencil).
  Thus for \(w=y_1^*z_1\cdots y_l^*z_l\) with letters among the \(x_j\) and identity, take the indicated coefficient of \(\prod_j\bar u_j v_j\) multiplied by \(2(-1)^{l+1}\) in size \(l\).
  Require independence of the insertion of identities and the spelling of the word, and \(m(1)=1\).
  Extend complex linearly to \(F\).
* Require \(m(ab)=m(ba)\), \(m(a^*a)\ge0\), and constants \(R_j<\infty\) such that
  \[
      m(a^* y^* y a)\le R_j^2 m(a^*a)
                \qquad (a\in F,\ y=x_j\text{ or }x_j^*).
  \]
* Require the complete formal identity
  \[
       \mathscr L_k(\Lambda)
          =\sum_{l\ge1}\frac{(-1)^{l+1}}{2l}
             (\operatorname{Tr}_k\otimes m)
                     \big((L_X(\Lambda)^*L_X(\Lambda))^l\big)         \tag{3}
  \]
  at every level, with the right side evaluated in formal letters.

The necessity follows from the trace series and the cited coefficient rule.
For sufficiency let \(I_m=\{a:m(a^*a)=0\}\).
Positivity gives a positive semidefinite Hermitian form by polarization, and the bounds make its radical a left ideal.
Traciality makes this ideal closed under adjoints, hence two-sided.
Complete \(F/I_m\) for \(\langle a,b\rangle=m(a^*b)\).
The bounded left multiplications give a \(*\)-representation.
The right multiplications are bounded as well by passing to adjoints.
They commute with the left action, so the cyclic vector is separating for the left von Neumann algebra.
Its vector state is faithful and normal and is tracial by separate weak continuity and density.
This is the tracial [GNS construction](../literature/pdf/AP18.pdf#page=51) with boundedness supplied at the level of polynomials.
Now the series converges near the origin and gives (1).
For a proposed quotient \(F/I\) the representation descends precisely when \(I\subseteq I_m\) and is faithful on that quotient precisely when \(I=I_m\).

Equality of the germs carries the generated von Neumann algebras to one another by the unitary identification of the polynomial spaces.
Conversely all germs follow from the marked law by (3).
Only the tracial algebra generated by the marked tuple is used, so its original inclusion into any larger ambient algebra is allowed by [C836](Yin_C_A0836_v1.md#inclusions).
In particular ordinary bounded resolvents and their entrywise traces are determined by the law.
For an invertible linear pencil in the affiliated sense the algebraic inverse may be unbounded.
A bounded inverse is detected separately by positive distance of the singular support from zero for a square matrix, using faithfulness and finiteness.
No unbounded resolvent is traced without an integrability condition.

### Ranks and rational charts

Use the [normalized Sylvester axioms](../audits/literature/JZLA20/Yin_U001.md#rank-and-closures) on all finite matrices.
For the tracial realization use the projection onto the closed range, or equivalently the dimension of the image on columns over \(L^0(\mathcal M)\).
Polar decomposition gives matrix additivity on direct sums and the bound on products.
For an upper block triangular map the image projected onto the last output contains the image of the second diagonal block, and its intersection with the first output contains the image of the first diagonal block.
Dimensions add by applying polar decomposition to the restricted projection on the closed image.
This proves the triangular inequality also for rectangular blocks.
The same proof on affiliated columns uses the algebraic projection summands of [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns), with the relative inverse giving an isomorphism of the two support summands.
In particular a square matrix has full trace rank precisely when it is a unit in the affiliated algebra.

All Sylvester ranks lie in the compact convex subset \(\mathcal P(\mathcal A)\) cut out by these closed linear conditions in the product of the intervals from zero to the smaller matrix size, using [product compactness as in C814](Yin_C_A0814_v1.md#finite-tests).
For a presentation \(F/I\) the restriction to \(F\) identifies this space with the face on which every defining relation has rank zero.
Indeed the product bound and subadditivity give zero on the whole two-sided ideal and then on matrices over that ideal by coordinate insertion.
Two lifts thus have equal rank, proving the converse.
Equation (2) is continuous affine and takes values between zero and \(l\) when the output has \(l\) rows, by row projection and subadditivity.
At the tracial point it equals \(\mathrm t(E)\) for the corresponding output projection by [C837](Yin_C_A0837_v1.md#projecting-a-solution-space), hence
\[
              V_E(e^{2t}I)=t\,\mathrm t(E).
\]
Thus (2) is visible even from the first scalar metric change, while all metrics retain the joint geometry.
We use (2) at a general rank as a numerical function of a specified system, without assuming the existence of orthogonal projections at that point.

For \(\rho\in\mathcal P(\mathcal A)\) universally invert all full square matrices over \(\mathcal A\) and divide by the ideal of elements of extended rank zero.
Denote the resulting ring by \(U_\rho\) and the canonical map by \(\phi_\rho\).
The extension exists by [C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units).
Every matrix of fractions has a single expression \(A+B D^{-1}C\) with blocks over \(\mathcal A\) and \(D\) full.
Its rank is forced by
\[
       \rho\begin{pmatrix}D&C\\-B&A\end{pmatrix}-\rho(D) .           \tag{4}
\]
This follows by multiplication by invertible unitriangular matrices, whose actions preserve rank by the product bound in both directions.
In particular the extension is unique and the quotient has faithful rank.
Every square matrix over it having full rank is invertible, since the border of any lift is then inverted.
The fiber works even when \(\phi_\rho\) has kernel.
Adjoint takes it anti-isomorphically to the fiber at \(\rho^*(M)=\rho(M^*)\), by universality, (4) and the equality of the corresponding zero ideals under adjoint.

At an integer rank, (4) shows that each nonzero scalar in this fiber has rank one and is invertible.
This gives a division ring generated as a division ring by the original image, since inverses of invertible matrices over a division ring use scalar operations.
Conversely a homomorphism generating a division ring in that sense gives an integer rank.
It factors through its full-matrix localization, exactly the extended rank-zero elements map to zero by (4), and its image from the localization is closed under further inversions by the same border argument.
This identifies the fiber with the given epic division ring, up to isomorphism over \(\mathcal A\).
Extremality follows from the [localization argument of C833](Yin_C_A0833_v1.md#matrix-units-and-extremality).
Indeed any convex decomposition inverts the same full matrices in each component and descends to normalized ranks on this division ring, where elimination forces uniqueness.

At the tracial rank the same localization and quotient identify the fiber with \(\operatorname{Rat}_{L^0(\mathcal M)}(\mathcal A)\), since the trace rank is faithful on the image and full matrices there are invertible in that ambient algebra.
For a \(*\)-algebra this equals the scalar division closure \(D_{\mathcal A}\).
To see this take a full square matrix \(D\) over \(\mathcal A\).
All leading principal blocks of the positive Gram matrix \(D^*D\) have full rank, since \(D\) is injective on the corresponding input columns.
By induction the leading block of size one less has inverse over \(D_{\mathcal A}\), and its last scalar Schur complement is a unit in the affiliated algebra.
Its inverse belongs to \(D_{\mathcal A}\) by scalar closure.
The block inverse gives \((D^*D)^{-1}\) and therefore \(D^{-1}\) over \(D_{\mathcal A}\).
The reverse inclusion follows by rational closure.
Neither argument identifies \(D_{\mathcal A}\) with the \(*\)-regular closure without an additional hypothesis.

For a precise sheaf statement refine the pointwise rank topology by declaring every integral rank level \(\{\rho(M)=i\}\) open for each finite matrix \(M\), including the intermediate levels.
In the original topology these are closed and need not be open.
For example on the algebra of a Haar unitary mix the regular rank with evaluation at one.
The pencil \(x-1\) is full only at the pure regular endpoint of this segment, and has rank zero only at the opposite endpoint.
In the refined topology take sections to be assignments to the fibers locally given by the same rational expression with admissible pivots.
They form a sheaf by locality and pointwise gluing.
A fraction at a point extends locally by its full pivot.
Equality of two such expressions at that point persists on a neighborhood after taking the common bordered difference.
To justify this last assertion, if the difference is \(A+BD^{-1}C\) with \(D\) of size \(j\), equality is the condition that its border have rank \(j\).
This is one of the stipulated open sets.
Then evaluation identifies the stalk of this sheaf with \(U_\rho\).
No such assertion about equality of germs is needed in the compact pointwise topology.

### Symmetries and the commutative case

Replace \(X\) by \(T X\) for \(T\in\mathrm{GL}_n(\mathbb C)\) acting on the column of generators.
Pull the row of probe coefficients back by \(T^{-1}\), fixing the constant slot, and use the conjugate change on formal adjoints.
This leaves the actual pencils identical.
Rewriting the presentation by this algebra isomorphism transports the marked relations, rank points, differential modules and all expression domains.
All direct sums use block sums of maps, metrics and projections and sums of scalar traces or ranks.
This follows from block evaluation, spectral calculus and the rank axioms.

Auxiliary similarity by \(S\in\mathrm{GL}_k(\mathbb C)\) preserves all algebraic ranks and transports inverses in each fiber.
In particular the algebraic resolvent of the pencil at \(\rho\) is \(\phi_\rho(L_X(\Lambda))^{-1}\) on its full locus.
Its upper right entry on a triangular input with full diagonal pencils \(L_1,L_2\) and off-diagonal \(B\) is
\(-\phi_\rho(L_1)^{-1}\phi_\rho(B)\phi_\rho(L_2)^{-1}\).
Likewise an expression can be evaluated in any representation into a matrix algebra over a unital target on the domain of its pivots.
For a fiber element independent of its spelling, use representations factoring through the fiber.
Inverting the written pivots alone does not impose the rank-zero quotient in an arbitrary target.

For analytic quantities with metric \(G>0\) on the coefficient space use the Euclidean calculation for \(G^{1/2}L G^{-1/2}\), transporting projections back.
Under \(SLS^{-1}\) with \(G'=(S^{-1})^*G S^{-1}\) the two Euclidean models are unitarily equivalent by \(G'^{1/2} S G^{-1/2}\).
This gives full covariance with transport and unitary covariance for the Euclidean metric kept fixed.
Equation (3) of [C837](Yin_C_A0837_v1.md#projecting-a-solution-space) gives the volume correction on a projected space if its coordinates change.
Already \(e_{12}\) and \(2e_{12}\) are similar scalar matrices with different Euclidean omitted logarithms, zero and \(\log 2\).
They also have different positive-scale logarithms.

For a square injective \(L\) even the Euclidean omitted logarithm is unchanged by similarity.
Along a smooth path \(S(t)\) from \(I\) to \(S\), write \(L_t=S(t)L S(t)^{-1}\), \(Z=S'(t)S(t)^{-1}\).
Such a path exists by matrix polar decomposition and diagonalization of unitaries.
Differentiating \(F_\epsilon(L_t)\) with \(L_t'=ZL_t-L_t Z\) gives
\[
  \Re\mathrm t_k\bigl(Z(P_\epsilon(L_t)-Q_\epsilon(L_t))\bigr),
\]
where \(P_\epsilon=\epsilon^2(L_t^*L_t+\epsilon^2 I)^{-1}\) and \(Q_\epsilon\) uses \(L_tL_t^*\).
This follows by the trace derivative in [C832](Yin_C_A0832_v1.md#relative-logarithms).
Both tend strongly to zero, since an injective square has dense range in this finite setting.
The derivative is bounded by \(2k\|Z\|\).
Integration gives difference tending to zero, hence equal limits even when the omitted logarithm is \(-\infty\).

If \(\mathcal A\) is commutative its generators are commuting normal operators.
Apply the commutative Gelfand representation to \(C^*(X)\) and represent the trace by the Riesz probability on its compact spectrum, as in the [commutative model in AP18](../literature/pdf/AP18.pdf#page=58).
The coordinates separate the characters since they generate, so this is the joint spectrum in \(\mathbb C^n\).
The measure \(\mu\) has full support by faithfulness.
All bounded operations are now fiber calculations on \(L_z=A_0+\sum_j A_j z_j\).
In particular
\[
 \nu(L)=\int\dim_{\mathbb C}\ker L_z\,d\mu(z),\qquad
 \mathcal P_\tau(L)=\int\sum_{s_i(L_z)>0}\log s_i(L_z)\,d\mu(z).
\]
Use continuous approximation for kernels and separate truncations of the two signs for logarithms.
For an injective square this gives the integral of \(\log|\det L_z|\), since the exceptional singular fibers have measure zero.
At a singular fiber even \(\operatorname{diag}(2,0)\) distinguishes the two conventions.
The joint spectrum and measure determine the entire marked law and hence the abstract presentation as well.
This reduction of the data does not identify every abstract Sylvester point with a character in the measured spectrum.

### Residues and normal variations

Write \(\mu_L\) for the singular law of \(L\), including zero.
The regularized potential is obtained from the germ by its reconstructed law, or by continuing along a real ray by the scalar trace integral.
For a \(k\)-square pencil it is \(k\log\epsilon+\mathscr L_k(\Lambda/\epsilon)\) with the latter continuation.
For a rectangular pencil use the input width.
Differentiating in \(\log\epsilon\) gives the trace of \(P_\epsilon(L)\), converging to the mass \(\nu\) at zero.
It follows by integration and averaging that
\[
 \lim_{\epsilon\downarrow0}\frac{F_\epsilon(L)}{\log\epsilon}=\nu .
\]
Removing \(\nu\log\epsilon\) before taking the limit leaves the integral of \(\frac12\log(s^2+\epsilon^2)\) on \(s>0\).
Monotone convergence after subtraction from a common upper bound gives \(\mathcal P_\tau(L)\), with the permitted infinite negative value.
This proves A4 without requiring determinant class.

The scalar residues are only one use of the limit.
For \(P=\pi_{\ker L}\), \(Q=\pi_{\ker L^*}\), [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) gives
\[
 \lim_{\epsilon\downarrow0}\big(F_\epsilon(L+\epsilon B)-F_\epsilon(L)\big)
      =\tfrac12\mathrm t\log(I+(QBP)^*QBP).
\]
It also gives the residues on every scale \(t^\alpha\) of a polynomial arc by linear interpolation of truncated system nullities.
The upper triangular rank increment of the same direction is \(r(QBP)\), by [C836](Yin_C_A0836_v1.md#normal-directions).
Thus rank change and the normal metric measure the same map.
No pair of divergent omitted logarithms is subtracted here.

For finite solution systems the more general metric in [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) needs just the two ranks in (2) to control convergence under bounded moment limits.
It includes every graph over the regular closure, with its finite relative logarithm even for unbounded entries.
For a boundedly invertible pivot [C838, (7)](Yin_C_A0838_v1.md#general-gluing-along-a-boundedly-invertible-pivot) also gives the absolute Schur formula with both kernel metrics.
Conversely all projected metrics in particular give all joint moments of the kernel of \([I_n,-X^{\mathsf T}]\).
Its entries recover \(X\) by the last-column ratios of [C832](Yin_C_A0832_v1.md#constant-directions-and-the-graph-of-the-generators).
This proves the equivalence in the statement.

### The differential of a presentation

Use \(\Omega^1(\mathcal A)=\ker(\mathcal A\otimes\mathcal A\to\mathcal A)\) with \(da=a\otimes1-1\otimes a\).
With the right enveloping action \(v\cdot(a\otimes b^{\rm op})=bva\), [C841](Yin_C_A0841_v1.md#decision-reviewed-conormal) proves the exact sequence at the middle and last terms
\[
  I/I^2\longrightarrow \Omega^1(F)\otimes_{F^e}\mathcal A^e
                \longrightarrow \Omega^1(\mathcal A)\longrightarrow0 .
\]
For a group presentation one can start with the free group algebra rather than polynomial inverse relations.
The two presentations give the same derivations after solving for the inverse-letter variations, since differentiating either inverse equation gives \(\delta(x^{-1})=-x^{-1}\delta(x)x^{-1}\) in bimodule notation.
In a two-diagonal representation \((\pi_1,\pi_2)\) the upper right entries are exactly derivations with the two induced actions.
The upper triangular inverse gives the corresponding derivative on a rational chart, with descent required for any further quotient.
The universal sequence therefore retains formal bimodule data even outside tracial targets.

For a finite relation list the same claim recovers the represented conormal operator \(J\) from normal measurements with one free letter.
In the free extension the test vector \(a z b\) has inner product with \(c z d\) equal to \(\tau(a^*c)\tau(d b^*)\).
These are the vectors of the coarse bimodule, also realized as Hilbert–Schmidt operators by \(aP_\Omega b\).
In the right action of the derivative matrix, a term \(a\otimes b^{\rm op}\) gives \(\rho_a K\rho_b\), where \(\rho\) is right multiplication.
On finite-rank operators the exact gauge identity is
\[
              [\rho_{r_i},K]=\sum_j[\rho_{x_j},\Psi_{ij}(K)]=0
\]
for the rows of \(r_i-1\).
The row-to-column adjoint identification and the distinction between the finite-rank image and its Hilbert–Schmidt closure are those of C841.
With the right augmentation the same derivative gives the ordinary Fox matrix on affiliated cocycles.
For the regular group trace, logarithmic variation and the diagonal embedding \(g\mapsto g\otimes(g^{-1})^{\rm op}\) transfer this normalized operator back to the two-sided one.
One must not apply the affiliated inverse to assert exact elimination on a smaller ideal.

### Passing between algebras

A trace-preserving inclusion identifies the smaller generated algebra normally in the larger one.
The tracial realization, all singular laws and affiliated operations restrict, and for **each** rank upstairs the rational fiber at its restriction embeds by (4).
These maps and the injective map on differential bimodules are proved in [C836](Yin_C_A0836_v1.md#inclusions).
Contravariant pullback on the entire rank spaces is by restriction of rank on matrices.
It need not be onto, as the diagonal in \(M_2(\mathbb C)\) shows.
These distinctions give the faithful tracial restriction in A6.

For an injective unital trace-preserving \(*\)-endomorphism \(\alpha\) of a coefficient algebra \(B\), use the canonical tracial ascending extension.
The direct limit of \(B\) under \(\alpha\) has the induced automorphism.
The ascending presentation equals its skew Laurent ring and the canonical trace kills nonzero heights.
For a matrix shifted to \(\sum_{j=0}^d C_j u^j\), the two coefficient matrices
\[
  (\alpha^i C_{j-i})_{0\le i,j<n},\qquad
  (\alpha^i C_{d+j-i})_{\substack{0\le i<n+d\\0\le j<n}}
\]
with missing coefficients zero have opposite monotone increment bounds for ranks and positive-scale log data.
[C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) proves these bounds, the exact variational and trimmed limits for the omitted logarithm, the uniform finite-section estimates for relative inverses and normal maps, and the greatest extension law on invariant abstract ranks.
An automorphism gives the cyclic case directly.
These results include singular systems and give explicit counterexamples to raw, uncorrected truncation.

For a finite connected graph of tracial algebras with unital trace-preserving \(*\)-edge embeddings use the reduced law of [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) on the generated von Neumann algebras.
It is prescribed by the vertex laws and vanishing of the edge-centered reduced path moments.
That claim proves existence and the tree change, the algebraic image qualification, the stable letter formula and gluing of derivations agreeing on incidence maps.
Consequently the canonical mixed data are determined, including the operator metrics, without privileging a commutative vertex.
For other tracial realizations one retains their own mixed moments, with the same restriction and presentation rules.
There can be neither a universal choice of all mixed moments from vertex laws alone nor unconditional analytic faithfulness on an amalgam of arbitrary dense \(*\)-subalgebras, by the two counterexamples in C839.
In particular the qualification is required already for one edge.
The algebraic rank space always uses the relations of the actual algebra.
On an algebraic amalgam over a regular ring in the sense that all rectangular matrices admit inner inverses, [C820](Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) also gives the greatest extension of matching Sylvester ranks.
For a further quotient one imposes the rank-zero conditions above.
We do not infer that every tracial extension is this greatest point.

### Free and coupled examples

For an amalgam over the scalar field, the reduced rule is ordinary free independence.
Given the marginal laws it recursively gives every mixed moment by removing centered alternating products, hence the matrix germs, tracial ranks, relative metrics and potentials.
In the free product of discrete groups the regular rank is moreover the greatest extension of the two regular group ranks by [C820](Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks).

A free Haar basis gives the free-field ranks on its positive polynomial algebra by [the free rank input in C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions).
Its affiliated rational closure is the free field also after adjoining the group inverses.
For a standard free semicircular family \(s_j\), use the full Fock space with left creation operators \(\ell_j\), right creation operators \(r_j\), and vacuum \(\Omega\).
Take \(s_j=\ell_j+\ell_j^*\).
The vacuum moments count noncrossing pairings of like indices, since annihilation removes the most recently created letter and a surviving term must return to the vacuum.
They are tracial by cyclic rotation.
Centered polynomials in a single \(s_j\) acting on the vacuum give sums of positive-length strings of that index.
Indeed the polynomials \(P_0=1,\ P_1=x,\ P_{l+1}=xP_l-P_{l-1}\) produce the corresponding strings, and prefix them to every string starting in another index.
Consequently alternating centered words have vacuum expectation zero, giving the free semicircular law, with the vacuum cyclic by the same construction.
The corresponding right semicirculars commute with the left ones and the vacuum is cyclic on the right, giving faithfulness.
The bounded duals satisfy \([s_i,r_j]=\delta_{ij}P_\Omega\) by evaluating at the vacuum and at nonempty words, compare [the right creation calculation for Miy22](../audits/literature/Miy22/Yin_U003.md#right-creation-adjoints-and-dual-systems).
[MSY23, Proposition 6.2](../audits/literature/MSY23/Yin_U005.md#definition-61-and-proposition-62-the-dual-system-route), [Theorem 3.1](../audits/literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) and [Theorem 5.6](../audits/literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences) now give the free field and the equality of the analytic and free polynomial inner ranks.
In a family of \(2n\) semicirculars the change to \(c_j=(s_{2j-1}+i s_{2j})/\sqrt2\) and their adjoints is invertible on the algebraic alphabet.
This realizes also the free \(*\)-polynomial algebra on \(n\) nonselfadjoint generators, with no assertion that a tuple and its adjoints generally constitute a free alphabet.

For a concrete coupled example take \(\mathrm{BS}(1,2)\) with \(tbt^{-1}=b^2\) and mark
\[
                        X_1=b+t,\qquad X_2=b-t.
\]
Write \(b=(X_1+X_2)/2,\ t=(X_1-X_2)/2\) throughout the relation and the unitary constraints.
Neither marked operator is normal.
For the first one the self-commutator is \(b^{-1}t+t^{-1}b-bt^{-1}-tb^{-1}\) with the convention \(X_1^*X_1-X_1X_1^*\), and for the second it is its negative.
The two terms of height one are distinct translations at that height in the dyadic group coordinates of [C842](Yin_C_A0842_v1.md#the-two-maps).
Thus neither generator can be obtained by algebraic operations inside a commutative \(*\)-subalgebra or by scalar spectral calculus in such an algebra.
Their own commutator has squared tracial \(L^2\) norm \(\|[X_1,X_2]\|_2^2=8\), since \(bt\ne tb\).

The affine scaling pencil [C838, (5)](Yin_C_A0838_v1.md#the-two-sided-scaling-pencil) with these substitutions has rank three, omitted logarithm \(\log4\), and regularized logarithm
\[
                   \log\big(\epsilon(\epsilon^2+2)\sqrt{\epsilon^2+4}\big).
\]
Its normal map gives the differential of the ordered cycle residual divided by four in its unitary coordinates, by (4) there.
For every matrix of the algebra, not only that pencil, [C839](Yin_C_A0839_v1.md#applying-the-comparison-to-the-scaling-groups) and [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) give the canonical trace computation, integral ranks, finite omitted logarithms and their full-output window limits.
The words are evaluated by the reconstructed group law.
Choosing a height to compute a limit does not enter the definition of (1) or (2).
For the same marking one obtains the two differential complexes by the invertible coordinate substitution.
[C842](Yin_C_A0842_v1.md#decision-reviewed-fox-complexes) shows why the affiliated and finite-rank lift conditions have to be kept separate.
[C843](Yin_C_A0843_v1.md#decision-reviewed-word-criterion) sharpens this to one rank-one output testing every list of retained group elements, with the threshold determined by noncyclicity of the subgroup generated by those whose allowed Schatten exponent exceeds one.
The latter statement concerns lists of group elements, not arbitrary linear combinations.

### Exact and bounded observations

Full information separates the marked tracial laws by (3), and gives the rank of every original and rational matrix by the projection and border formulas.
One can also recognize the canonical group trace by only two **nonlinear** exact positive-scale measurements, by [C840](Yin_C_A0840_v1.md#decision-reviewed-trace-test).
Take the inner column on the coarse bimodule and repeat on the diagonal representation.
Equality of their two trace logarithms at a single positive scale characterizes the regular trace on a faithful group algebra.
The coefficients in the difference are positive word weights multiplying \(|\sigma(g)|^2(1-|\sigma(g)|^2)\).
This is a way to select a trace without assuming that its rank is integral.

On the fixed finitely presented torsion-free amalgam of [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests), the regular rank is a division point.
The regular edge trace and reduced continuity on the free subgroup select its tracial law.
Exact vertex data, all abelian subgroup ranks, all ranks and truncated differential ranks of any bounded complexity and the stable observations specified there still admit strictly smaller faithful fractional extreme ranks.
Each alternative has a square kernel discrepancy \(1/4\).
Alternatively, with faithful reduced continuity and the free subgroup fixed, [C835](Yin_C_A0835_v1.md#decision-reviewed-exact-observations) retains all ranks over a prescribed countable subfield, all bounded-complexity ranks over \(\mathbb C\), and exact values of any finite list of the scalar integrals specified there.
It allows any prescribed \(0<\delta<1\) for the kernel of a scalar group-ring element, releasing the whole edge trace and extremality.
These two families also give the exponential precision obstruction of C840.
The quantifiers are simultaneous within each family, not across the incompatible edge and reduced conditions.

Both observations about failure of separation are comparisons of actual tracial realizations and signatures, not restrictions to a chosen formula on the signatures.
Any rule on an admissible framework factoring through the indicated exact data and neighborhoods, or the indicated finite adaptive replies, must give the same acceptance at the exhibited alternatives when accepting the canonical signature as specified there.
This includes the corresponding observations of the present framework.
For example (2) uses just two matrix probes, bounded-order slopes use bounded triangular matrices, and for group markings the one-sided Fox matrices with coefficients in the original group algebra are matrix probes as well.
The normalized two-sided identification for the canonical trace does not transfer to an arbitrary alternative trace.
Tensor measurements of the whole law to infinite precision need not have this form, as (3) of C840 demonstrates.
The alternative traces do not violate the regular-trace assertion of [A0004](../tasks/Yin_T_A0004_v2.md#contract).

## Current assessment

[Selected decision](#decision-reviewed-spectral-model)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:18 |
| status | open |
| reason | The representation of the joint data, all six axioms and the exact scope of the separation tests require a combined independent check. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The single-germ reconstruction, spectral structure over the rank space, six axioms, examples and separation conclusions. |
| argument | [Argument](#argument) | Coefficient positivity, full-pivot charts and topology, metric and differential identities, restriction and gluing, and the free and coupled tests. |
| dependency | [C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units) | Full-matrix localization, faithful quotient, bordered presentations and [product compactness](Yin_C_A0814_v1.md#finite-tests). |
| dependency | [C820](Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) | Greatest rank on algebraic amalgams over regular rings and the free group product specialization. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Trace derivatives, the normal limit, all orders of the truncated series, coefficient and projection reconstruction. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free Haar rank input and extremality via localization at full pivots. |
| dependency | [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | The exact fixed amalgam, positive trace regimes and bounded observations on faithful extreme ranks. |
| dependency | [C835](Yin_C_A0835_v1.md#decision-reviewed-exact-observations) | The reduced alternatives for finitely many exact integrals and the countable coefficient test. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Inclusions, the natural extension, both finite windows, relative inverses and normal rank increments. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Two-scale volume, projected relations, regular closure and graph convergence. |
| dependency | [C838](Yin_C_A0838_v1.md#decision-reviewed-relation-metrics) | Metric corrections for singular Schur complements, scaling pencils and cycle measurements. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced graph laws with the algebraic image qualification, cocycle gluing and exact scaling model applications. |
| dependency | [C840](Yin_C_A0840_v1.md#decision-reviewed-trace-test) | Exact two-tensor test for a faithful group trace and precision bound. |
| dependency | [C841](Yin_C_A0841_v1.md#decision-reviewed-conormal) | Conormal and triangular calculus, free measurement, finite-rank adjunction and group diagonal. |
| dependency | [C842](Yin_C_A0842_v1.md#decision-reviewed-fox-complexes) | Dyadic coordinates and distinction between affiliated and finite-rank solutions. |
| dependency | [C843](Yin_C_A0843_v1.md#decision-reviewed-word-criterion) | Rank-one criterion for arbitrary finite group-element lists in the scaling group. |
| dependency | [MSY23 dual criterion](../audits/literature/MSY23/Yin_U005.md#definition-61-and-proposition-62-the-dual-system-route) | Bounded duals imply the maximal dimension condition and thus the free ranks by [Theorem 3.1](../audits/literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) and [Theorem 5.6](../audits/literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences). |
| support | [AP18](../literature/pdf/AP18.pdf#page=51) | Tracial GNS and the [commutative Gelfand representation](../literature/pdf/AP18.pdf#page=58) in their standard bounded conventions. |
| support | [Miy22](../audits/literature/Miy22/Yin_U003.md#right-creation-adjoints-and-dual-systems) | Comparison for the right creation commutator on the semicircular model. |
| support | [L110 v6](../ledger/Yin_L_A0110_v6.md#intrinsic-sylvester-kvv-architecture) | Prior architecture, unstarred alphabet, gauge calibrations and model questions. |

### Decision reviewed-spectral-model

| Field | Value |
| --- | --- |
| date | 2026-12-20T02:27 |
| status | proved |
| reason | The coefficient conditions reconstruct the marked law. Projected relation volumes couple the dimensions, analytic normal maps and differential of a presentation. The construction satisfies all six axioms with the stated metric and mixed trace rules. The two separation regimes keep their different observation classes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The single-germ reconstruction, spectral structure over the rank space, six axioms, examples and separation conclusions. |
| argument | [Argument](#argument) | Coefficient positivity, full-pivot charts and topology, metric and differential identities, restriction and gluing, and the free and coupled tests. |
| dependency | [C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units) | Full-matrix localization, faithful quotient, bordered presentations and [product compactness](Yin_C_A0814_v1.md#finite-tests). |
| dependency | [C820](Yin_C_A0820_v1.md#decision-reviewed-coproduct-ranks) | Greatest rank on algebraic amalgams over regular rings and the free group product specialization. |
| dependency | [C832](Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Trace derivatives, the normal limit, all orders of the truncated series, coefficient and projection reconstruction. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free Haar rank input and extremality via localization at full pivots. |
| dependency | [C834](Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | The exact fixed amalgam, positive trace regimes and bounded observations on faithful extreme ranks. |
| dependency | [C835](Yin_C_A0835_v1.md#decision-reviewed-exact-observations) | The reduced alternatives for finitely many exact integrals and the countable coefficient test. |
| dependency | [C836](Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Inclusions, the natural extension, both finite windows, relative inverses and normal rank increments. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Two-scale volume, projected relations, regular closure and graph convergence. |
| dependency | [C838](Yin_C_A0838_v1.md#decision-reviewed-relation-metrics) | Metric corrections for singular Schur complements, scaling pencils and cycle measurements. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced graph laws with the algebraic image qualification, cocycle gluing and exact scaling model applications. |
| dependency | [C840](Yin_C_A0840_v1.md#decision-reviewed-trace-test) | Exact two-tensor test for a faithful group trace and precision bound. |
| dependency | [C841](Yin_C_A0841_v1.md#decision-reviewed-conormal) | Conormal and triangular calculus, free measurement, finite-rank adjunction and group diagonal. |
| dependency | [C842](Yin_C_A0842_v1.md#decision-reviewed-fox-complexes) | Dyadic coordinates and distinction between affiliated and finite-rank solutions. |
| dependency | [C843](Yin_C_A0843_v1.md#decision-reviewed-word-criterion) | Rank-one criterion for arbitrary finite group-element lists in the scaling group. |
| dependency | [MSY23 dual criterion](../audits/literature/MSY23/Yin_U005.md#definition-61-and-proposition-62-the-dual-system-route) | Bounded duals imply the maximal dimension condition and thus the free ranks by [Theorem 3.1](../audits/literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) and [Theorem 5.6](../audits/literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences). |
| support | [AP18](../literature/pdf/AP18.pdf#page=51) | Tracial GNS and the [commutative Gelfand representation](../literature/pdf/AP18.pdf#page=58) in their standard bounded conventions. |
| support | [Miy22](../audits/literature/Miy22/Yin_U003.md#right-creation-adjoints-and-dual-systems) | Comparison for the right creation commutator on the semicircular model. |
| support | [L110 v6](../ledger/Yin_L_A0110_v6.md#intrinsic-sylvester-kvv-architecture) | Prior architecture, unstarred alphabet, gauge calibrations and model questions. |
| review | [R798](../audits/reviews/Yin_R_A0798_v1.md#finding) | Independent full check of the coefficient characterization, spectral construction, six axioms, examples, all inputs at use and separation scope. |
