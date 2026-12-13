---
author: Yin
---
# Independent review of tensor differences and extension of the coefficient ring

## Tensor differences

At 2026-12-13T07:51 UTC I completed the independent review for Yin of the [C453 v1 candidate dated 2026-12-13T07:24 UTC](../../claims/Yin_C_A0453_v1.md#decision-tensor-differences).
I received the fixed worktree candidate, the research objective and a list of interfaces to check in a separate context.
I had no part in development or repair and saw no drafts, development discussion, proposer defenses or prior verdict on C453.
I was told that C451 had been independently reviewed.
I reconstructed the argument and reported my initial findings before reading the earlier reviews of the inputs.

The [argument](../../claims/Yin_C_A0453_v1.md#argument) establishes the entire [statement](../../claims/Yin_C_A0453_v1.md#statement).
I found no unresolved mathematical dependency.
In particular (1) counts the whole kernel, and (7) includes singular rectangular pencils with nonzero generic kernel.
The group application transfers a Fourier support restriction under the indicated hypotheses on direct powers.
It leaves the scalar integrality question open.

### Affiliated matrices and central weights

I checked [AP18, Theorem 7.2.8, pp. 105–106](../../literature/pdf/AP18.pdf#page=111) in the undated 338-page draft identified in the [source record](../literature/Miy26/Yin_U004.md#miy26-u004).
Normalization of each nonzero finite trace gives the required faithful normal tracial state, also on a matrix algebra or a nonzero corner.
We can use sums and products in the resulting affiliated algebra throughout.
For a finite family the common right denominator \(d:=(1+\sum_i x_i^*x_i)^{-1/2}\) has full support and
\[
             \sum_i (x_i d)^*(x_i d)=1-d^2\le 1 .
\]
Thus every numerator is bounded, with the adjoint argument giving a common left denominator.
Indeed boundedness of the positive sum bounds the norm of every \(x_i d\) on the dense common product domain, and closure gives the bound everywhere.
A normal unital inclusion preserves full support by spectral calculus.
Clearing the two inverse denominators on the right tests equality of fractions by a bounded equality, and factoring \(d^{-1}f=u v^{-1}\) gives the bounded identity \(du=fv\) for multiplication.
Adjunction interchanges the left and right descriptions.
This verifies the extension and the commutation of separate tensor factors, including inverses, without assuming that arbitrary Hilbert space vectors lie in successive domains.

For a polar decomposition \(x=v|x|\), inverting the modulus on its support gives \(x^\dagger=|x|^\dagger v^*\).
A map between projection modules carries its initial support module isomorphically onto its image, with the relative inverse giving the inverse isomorphism.
The orthogonal complement of the initial support in the domain is the kernel.
The partial isometry commutes with the matching amplifications of any central weight.
Cyclicity therefore identifies the two paired support traces, including for nonselfadjoint weights.
This proves the additivity and invariance under module isomorphism used below.
The argument uses only traces on bounded projections with bounded multipliers.

### A factor without eigenvalues

If \(X-\lambda\) has zero kernel, both supports are full by finiteness and faithfulness.
Thus when \(X\) has no eigenvalues all nonzero scalar polynomials in \(X\) are units, by factorization over \(\mathbb C\).
For \(l\ge2\) I checked the free product input in [AP18, §5.3, pp. 71–73](../../literature/pdf/AP18.pdf#page=77).
Proposition 5.3.3 gives the trace and inclusion requirements, and the construction on pp. 72–73 gives existence for a pair of tracial von Neumann algebras.
The two weights \(1/l,1-1/l\) are positive.
The reduced words give freeness and the vacuum is separating by the commuting right actions.
No factor or separability assumption is needed.

Left multiplication by \((1+WW^*)^{-1/2}\) preserves the kernel of \(W\) and makes \(W_0W_0^*\le1\).
Every nonzero scalar projection \(Q\) has a nonzero column, so \(WQ\) contains a unit and \(\operatorname{rk}(W_0Q)=1\) for the normalized factor trace.
For the common kernel \(P\), faithfulness gives \(P\le Q:=s(E(P))\), where \(E\) applies the trace entrywise.
The two matrix algebras are free over \(M_l(\mathbb C)\) since centering a matrix centers every entry.
Thus the [two-row argument of C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) applies here with the group normal form replaced by this freeness check.

Specifically, the common kernel of the rows cut on the right by \(Q\) is \(e:=P+I_l-Q\).
Its expectation has a bounded inverse by full support in the finite-dimensional base.
For the two individual kernel projections \(e_j\), the positive variables \(I_l-e_j\) are free over that base and their sum has kernel \(e\).
I checked [BBL21, arXiv v2, Theorems 3.2 and 3.5(vii), pp. 6–8](../../literature/pdf/BBL21--arxiv-v2.pdf#page=6) with the [source qualifications](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint) and [R20 v13](Yin_R_A0020_v13.md#whole-finding).
At zero, with the matrix trace normalized to a state, the shifted kernel intersection gives \(b_j e=0\) for each shift.
Bimodularity gives \(b_jE(e)=0\), hence \(b_j=0\).
The trace identity then applies to the actual \(e_j\).
Equivalently, the invertible \(\beta_j^{1/2}\) in Theorem 3.2 carries each shifted kernel onto the kernel in (iv), so taking traces in (iv) and summing by (v) gives \(1+\tau(e)\) for the normalized trace.
This uses the kernel of \(X_j-b_j\) in the source notation, with the signs and shifts as checked in the source record.
After restoring the matrix trace and subtracting the complementary kernel, a nonzero \(P\) would satisfy
\[
      \operatorname{tr}(P)
       =\operatorname{Tr}_l Q-1-(1-1/l)\operatorname{Tr}_l Q
       \le 0 .
\]
This excludes \(P\ne0\), even at full expected support.

Consequently \(C=WP_l\) has initial projection \(P_l\) of trace one and full final projection.
Its relative inverse \(Z\) identifies those modules, and this identification persists after tensoring with the second factor.
The first \(l-1\) columns of \(ZXC\) are the shifts since \(X X^{j-1}p=X^jp\) and \(ZC=P_l\).
Starting at the bottom, each row except the first determines the preceding coordinate from later ones.
Hence the kernel injects by its last coordinate into the \(p\otimes1\) module of dimension \(1/l\) for the normalized traces.
The first equation can only reduce that dimension.
The original kernel has that upper bound for every \(l\) by trace preservation, so it vanishes.
Exchange of factors and rescaling of traces preserve this conclusion.

### Root projections and the remaining corner

The Bézout decomposition for relatively prime polynomials acts on affiliated columns, where both polynomial factors commute.
The two summands lie in the two kernels and the same identity makes their intersection zero.
Finite root sums are therefore projection modules killed by a product polynomial, with additive dimensions even for nonorthogonal summands.
Taking maxima of the finitely many requested orders for each root bounds every finite subsum in (3) by \(\tau(1)\).
Faithfulness gives countability, and the product of the two dimension bounds times \(\|a\|\|b\|\) bounds the absolute series in (1).

For increasing finite root sums \(P_i\uparrow P_X\), replacing \(P_X\) by \(P_i\) on the right of \((1-P_X)X P_X\) incurs rank at most \(\tau(P_X-P_i)\).
The approximants vanish by invariance.
In the complementary corner an eigenvector column \(\xi\) satisfies \((X-\lambda)\xi\in P_X U_M\).
If \((P_X-P_i)(X-\lambda)\xi=0\), an annihilating polynomial for \(P_i\) multiplied by the factor \(z-\lambda\) kills \(\xi\) upon evaluation at \(X\).
Combining repeated factors before applying Bézout puts \(\xi\) in \(P_X U_M\), hence \(\xi=0\).
This gives an injection of the entire eigenspace module into every tail, forcing dimension zero.
The empty finite sum has annihilator \(1\), so the argument also covers an empty root list.

Invariance makes the four tensor blocks upper triangular in the stated order.
Each diagonal block outside the first has a factor with no eigenvalues in its own corner.
Backward substitution puts the full kernel in the first block, with zero corners omitted.
Projection of this kernel onto the complement of \(P_i\otimes Q_i\) there has kernel exactly the restricted kernel.
The difference of the nested kernel projections thus has trace bounded by the trace of the omitted corner, tending to zero by normality.
Multiplying by the product of the weight norms controls the paired error.
There is no need to identify an infinite algebraic sum with the module of its join.

The finite direct-sum maps and their inverses tensor by multiplication of the commuting entries from the two factors.
Unequal roots give an invertible block by a finite geometric series.
For a common root the map \(L^{j-1}\) has kernel \(K_{j-1}\) on \(K_j\) and image \(V_j\), proving (4) by paired additivity.
The inclusions \(V_{j+1}\subseteq V_j\) make \(w_j=v_j-v_{j+1}\) projections.
At level \(i\), applying \(L^{i-1}\) to the lifted copies \(L^{j-i}s_j\) for \(j\ge i\) gives the separate inclusions with direct sum \(V_i\).
Thus these copies are independent modulo \(K_{i-1}\) and exhaust \(K_i/K_{i-1}\).
Induction yields the asserted chains and the action between adjacent levels.

For lengths \(i,j\) the boundary equations kill the antidiagonals with coordinate sum greater than \(1+\min(i,j)\).
The remaining \(\min(i,j)\) antidiagonals each have one free entry on \(w_i\otimes w'_j\).
Counting a copy for every \(k\le i,j\) and summing the differences \(w_i,w'_j\) gives the product of the paired traces of \(v_k,v'_k\).
This proves (1) by the tail estimate and absolute convergence.
In particular it gives the unnormalized Jordan block count and reduces to ordinary atoms for normal operators since the kernels of powers of each shifted operator do not grow.

### The Hilbert–Schmidt centralizer

I checked [JZ19, journal pp. 522–526](../../literature/pdf/JZ19.pdf#page=59), including (24), Proposition 9.3, Corollary 9.4 and Propositions 9.7 and 9.9, against the [source unit](../literature/JZ19/Yin_U001.md#hilbert-schmidt-mechanism).
Under the source's right action, \(\tau_1(A^*)\) applies the entrywise conjugate of the adjoint on the dual coordinate, and \(\tau_2(A)\) acts on the second coordinate.
For bounded \(A\), on a rank-one tensor the first action precomposes its functional by \(A\), while the second applies \(A\) to its value.
For \(A=B_1^{-1}C_1=C_2 B_2^{-1}\), multiplying the difference on the right by the affiliated unit \(\tau_1(B_1^*)\tau_2(B_2)\) leaves its kernel unchanged in this convention.
The result is the bounded difference \(\tau_1(C_1^*)\tau_2(B_2)-\tau_1(B_1^*)\tau_2(C_2)\), giving exactly \(C_1DB_2=B_1DC_2\) for the Hilbert–Schmidt operator \(D\).
The fraction and support argument above makes the cancellation valid on the affiliated module, whose kernel projection is also the Hilbert space kernel projection.
This avoids any domain assertion for a raw unbounded commutator.

The first factor at \(\lambda\) uses the conjugate of \((A^*-\bar\lambda)^j\).
Polar equivalence for \((A-\lambda)^j\) gives equal kernel traces for it and its adjoint, and conjugation preserves projection traces.
Taking successive differences therefore pairs each layer with its own dimension in (5).
For a free cocompact \(H\)-set with \(k\) orbits and matrix size \(n\), the two factor units have trace \(nk\) each and the product unit has trace \((nk)^2\).
The index \(j\ge1\) here corresponds to \(j-1\) in [C2](../../claims/Yin_C_A0002_v1.md#statement).
I used [R3](Yin_R_A0003_v1.md#whole-argument-finding) only to check the scope of the earlier lower bound and its amplification.
That review did not supply the unbounded Corollary 9.4 calculation or the reverse inequality.
The finite matrix equality in Proposition 9.7 and the affiliated lower bound in Proposition 9.9 are correctly distinguished.

### The fixed central weight

For a rectangular \(A\) with kernel projection \(p_A\), the two maps stacked to recover (6) have the commuting kernel projections \(p_A\otimes I_n\) and \(I_n\otimes p_A\).
Pairing their product with \(a\otimes a^*\) gives \(\lvert\operatorname{tr}_M(a p_A)\rvert^2\), so the tensor hypothesis includes vanishing over \(S\) itself.
The zero matrix in particular gives \(\tau(a)=0\).

I checked [JZ19, §§3.3–3.4, pp. 477–479](../../literature/pdf/JZ19.pdf#page=14) with the [regularity record](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
The involution is positive definite in an affiliated algebra, as seen by writing \(\sum_i x_i^*x_i\) as the Gram matrix of a column and using polar decomposition.
It remains so on subrings.
Matrix regularity, uniqueness of the relative inverse and zero padding thus give the actual rectangular inverses over the regular closure.
The recursive construction in Proposition 3.4 and the [coordinate equations of C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) apply to the given unital \(*\)-subring.
In those equations \(y=x^*w\) imposes initial support and \(x^*(xy-v)=0\) specifies \(xy\) as the range component of \(v\).
They characterize \(y=x^\dagger v\) even if \(w\) is nonunique.
Sums, products and adjoints therefore require only finitely many equations over \(S\).

Selecting the output coordinates of a projection so represented has kernel the auxiliary system with all selected coordinates set to zero.
Both resulting kernel pairings vanish by (6), with zero correction if there are no auxiliary variables.
This is [C399 v4, (8)](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) at the identity projection, using centrality in the polar comparison.
I checked the unchanged algebraic steps with [R172 v2](Yin_R_A0172_v2.md#relative-inverses-coordinates-and-tensor-relations) and [R341 v4](Yin_R_A0341_v4.md#from-finite-systems-to-8).
The ambient group plays no role in these steps.

Each of the three terms of [C417, (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits) has rank at most that of the matrix difference.
Thus relative inversion and supports are rank continuous, as checked in [R359](Yin_R_A0359_v1.md#rank-limits-and-extrema).
Taking left supports of matrix approximants gives projection approximants, and a difference of projections has norm at most one.
Consequently the weighted trace error is at most \(\|a\|\) times the rank error.
Finite joins follow by concatenation, meets by complements, and increasing sequences converge in rank to their join by normality.
These arguments establish all the stated operations on \(E(S)\) without a positive lower bound on nonzero ranks.

For the circle variable, extension by zero sends each exact window solution into the full kernel and sends the closed window image into the full closed image.
Compression of these inclusions gives the two projection inequalities of the [window argument](../../claims/Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action), as in [R353](Yin_R_A0353_v1.md#finite-windows-and-restriction).
The diagonal Fourier blocks are constant and their trace is the global trace by the constant Fourier vector, also after multiplication by the weight.
Subtracting the window nullity from \(L(n-\operatorname{rk}B)\) leaves at most \(2d\operatorname{rk}B\).
The compression difference is positive, so the absolute weighted error is at most \(\|a\|\) times this bound even for complex weights.
Division by \(L\) gives vanishing.

Applying this twice on the square uses two independent circles, so the reordered ring contains the required \(B_0^{(2)}\).
The normal factor inclusions preserve the regular operations and rank limits.
Thus the corner kernel of \(T\otimes q-q\otimes T\) is over the rank closure of this ring, by taking the kernel relative to \(q\otimes q\).
In (1) the two weights on the corners are adjoints and commute with the corner projections.
The two layer traces are conjugates with the inherited traces in both factors.
Every term in the resulting sum is nonnegative, so the \((\lambda,1)\) term vanishes.
This proves (8) even when \(\lambda\) does not belong to the ring.

### Rectangular pencils

Projection onto the first coordinate in the linearization has inverse \(x\mapsto(x,\lambda x,\ldots,\lambda^d x)\) on the polynomial kernel.
It preserves the paired dimension.
For a bounded matrix polynomial \(P\) of degree at most \(d\), the [Vandermonde argument of C22](../../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration), checked also in [R53](Yin_R_A0053_v1.md#whole-argument-finding), bounds the sum of rank deficits from the supremum \(R\) on every finite set by \(dR\).
At the expansion point \(z_0\) take vector polynomials of degree \(<m-d\) with coefficients in the initial space of \(P(z_0)\), for \(m>d\).
The first nonzero coefficient has nonzero image under \(P(z_0)\), and multiplication by \(P\) followed by evaluation at \(m\) distinct points is injective since the product has degree \(<m\).
Taking the supremum at the expansion point gives the bound and hence at most countably many exceptions.
A common bounded left denominator preserves all ranks for a finite list of affiliated coefficients.
Extension by zero makes this argument applicable to the block maps between different projection modules.

For each constant \(z\), the translated circle \(t-z\) meets the exceptional set in a Haar null set.
The kernel trace can be integrated using \((I+k H(t))^{-1}\downarrow\pi_{\ker H(t)}\) for the positive Gram matrix \(H(t)\).
These are bounded continuous operator functions before taking the limit, so no separable decomposition hypothesis is needed.
This proves (9) separately for each \(z\).
If \(r=0\) the two Fourier coefficients vanish, giving the zero pencil.
For positive \(r\), the inverse of \(A_0\) between its supports identifies the output \(q\) with \(p\) and gives (10) with \(\operatorname{tr}(p)=r\).

Off a countable set and zero, \(p+zC\) is a unit by (3) and finiteness.
The rank \(r\) is already attained by this corner, so its Schur complement vanishes.
Removing a scalar factor \(z\) from the second input column gives the auxiliary block rows \((p+zC,D),(zE,F)\).
Their rank at zero cannot exceed the generic rank \(r\), while elimination at zero gives \(r+\operatorname{rk}F\).
Hence \(F=0\).
Starting with \(E(p+zC)^{-1}D=0\) generically, the next auxiliary matrix with rows \((p+zC,C^jD),(E,0)\) has rank \(r\) generically and \(r+\operatorname{rk}(EC^jD)\) at zero.
This forces \(EC^jD=0\), and the displayed resolvent identity supplies the next generic equality.
Thus (11) holds before introducing the possibly exceptional parameter \(s=t-\lambda\).
The proof uses no substitution of \(s\) into an inverse known only at generic constant \(z\).

For every \(\lambda\), \(s\) is a central affiliated unit, even on the unit circle.
On finite sums of the images of \(C^jD\), the next powers give invariance in the join \(v\) and (11) gives annihilation by \(E\).
Rank continuity passes both assertions to \(v\).
The complementary range projection \(f\) of the row on \(v\) and \(1-p\) satisfies \(fD=0\) and \(fC_v=-s^{-1}f\).
Since \(C_v^jD=C^jD\), this kills every image defining \(v\) and forces \(f=0\).
The row is onto on affiliated columns, so its kernel pairing is that of \(1-p\), zero by the circle test on \(A_0\).
This accounts for a generic kernel of arbitrary dimension.
In the example \(A=(1,0), B=(0,1)\), the column \((t,1)^{\mathsf T}\) generates the kernel of \(A_0\) and \(B\) maps it to the unit, so \(v=p\).

The remaining \(w\) and \(1-q\) outputs impose exactly (12), and the surjective row cancels the \(v\) output of every such solution.
The intersection defining \(u\) is a countable meet over \(E(B_0)\), and a shift of the test index proves its invariance under \(C_w\).
For a solution of (12), \(C_w^j\xi=(-s^{-1})^j\xi\) gives all the tests by centrality.
Conversely on \(u\) the zeroth test is automatic, leaving just \(u+sL\).
All projections \(v,w,u\) used in this reduction are independent of \(\lambda\).

Put \(k_j:=\pi_{\ker L^j|_u}\).
If \(cLc\,\xi=0\) on \(c\), then \(L\xi\) lies on \(b\), and \((b-k_j)L\xi=0\) would put \(\xi\) on \(k_{j+1}\le b\), hence give \(\xi=0\).
Injection into every tail makes \(L_0\) a unit on \(c\).
On \(k_j\), \(b+s b L b\) has inverse given by the finite geometric series.
Its kernel on \(b\) therefore projects injectively onto a submodule of each tail \(b-k_j\), again forcing zero dimension.
In the upper triangular decomposition the invertible first block now gives a unique lift of each solution on \(c\).
If \(c=0\) there is no remaining term.
Otherwise \(L_0^{-1}\) belongs to the base rank closure by relative inversion.
Left multiplication gives the eigenvalue equation at \(\lambda\) for \(L_0^{-1}+tc\) over that closure, precisely the input to (8).
The original pencil is independent of \(t\), and Haar probability preserves its pairing.
This proves (7) for every rectangular matrix, with no regular pencil or scalar specialization assumption.

### Direct powers and the scope of the reduction

For a finite conjugacy class \(C\) of an infinite-order \(g\), the average \(a\) of the inverse elements is central.
Pairing with \(a\) is unchanged by center expectation and reads the coefficient at \(g\) there.
The class at \((g,g^{-1})\) is \(C\times C^{-1}\), giving exactly \(a\otimes a^*\).
For \(S=K[J]\), the two-factor ring equals \(K[J^2]\) since the scalar on a group basis tensor may be placed in either leg.
Integer denominators first give the rational test.
At each adjunction, every finite collection of coefficients in \(K(\lambda)\) has a common scalar denominator nonzero at \(\lambda\), including for algebraic \(\lambda\).
Real adjunctions and adjoining \(\mathrm i\) preserve conjugation stability, as needed for the next step.

An integral test on \(G^{2^s}\) descends to any smaller power by tensoring the matrix and the weight with identities on the unused coordinates.
After \(j\) adjunctions the conclusion holds for all the powers up to \(2^{s-j}\), since (7) uses the square of each current group.
This includes \(s=0\).
Every complex group-ring matrix requires only finitely many real and imaginary parts and \(\mathrm i\).
Infinite conjugacy classes have zero coefficients by square summability, with no countability assumption on the group.
The subgroup expectation therefore fixes the central trace, and the same vanishing extends to projections over the rank closure by the coordinate and approximation arguments.
[C450](../../claims/Yin_C_A0450_v1.md#statement) and [R392](Yin_R_A0392_v1.md#field-towers-cardinality-and-limits) concern diagonal elements on the powers.
That comparison supplies no premise for the inverse in the second coordinate here.

For \(W=C_J(g)\) the finite coset matrix of an integral \(J\)-matrix is integral over \(W\).
Its diagonal blocks read the coefficients at \(ugu^{-1}\) for \(uW\in J/W\), each once.
The trace at \(g\) of the amplified kernel is therefore \([J:W]\) times the central coefficient, as in [C419](../../claims/Yin_C_A0419_v1.md#traces-against-a-fixed-unitary) and [R361](Yin_R_A0361_v1.md#coefficients-of-center-valued-dimensions).
The determinant bound descends from \(J^2\) to \(W^2\) since the smaller operators act identically on each right coset and the group trace reads the identity coset.
I checked the application of [C451, (4)](../../claims/Yin_C_A0451_v1.md#the-determinant-identity) with [R393](Yin_R_A0393_v1.md#singular-fibers-and-the-sign-of-the-series).
Here \(g\) is central in \(W\), and the determinant bound makes the fixed logarithm of \(Y\) finite and nonnegative.
The triangular logarithms cannot remain nonnegative with a strictly negative linear slope, so the first squared coefficient in that series vanishes.
This proves (13) on \(J\) and supplies exactly the starting hypotheses above.

I reuse [R393 on the class average](Yin_R_A0393_v1.md#the-class-average-and-the-rank-closure) and [on the consequences of support](Yin_R_A0393_v1.md#denominators-blocks-and-deletion) for the unchanged implications of [C451](../../claims/Yin_C_A0451_v1.md#statement).
For torsion-free groups under the stated determinant bounds the central trace is constant and \(d(G)=\iota(R_G)\), allowing infinity.
For finite \(d(G)\), also with torsion, the central block projections lie in the finite subgroup algebra of \(\Delta^+(G)\), giving \(D_G=R_G=E_G\).
Thus in the finitely generated torsion-free case under these bounds a failure of [complete deletion](../../tasks/Yin_T_A0003_v3.md#contract) requires unbounded scalar nilpotence index.
The argument establishes no converse and does not derive the integer value required by [A0001](../../tasks/Yin_T_A0001_v1.md#contract) from constancy.
The reduction removes the need for field-embedding invariance in this transfer, while the integral tests themselves remain hypotheses.

### Source completeness and limits

The cited inputs suffice at the indicated scopes.
I accept the tracial affiliated algebra, tracial free product and operator-valued subordination results at the checked hypotheses.
I inspected the statements, constructions and selected proof steps identified above, including the denominator clearing in Corollary 9.4.
I did not re-audit the analytic foundations, compare the final journal text of BBL21 or assess priority.
The earlier project reviews cover only their indicated unchanged inputs.
This finding concerns the full C453 v1 proof and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Tensor differences](#tensor-differences) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Tensor differences](#tensor-differences) | [Statement](../../claims/Yin_C_A0453_v1.md#statement) | All finite faithful normal traces, central weights, affiliated matrices, equality (5), transfer (7) and the group conclusions. |
| [Tensor differences](#tensor-differences) | [Argument](../../claims/Yin_C_A0453_v1.md#argument) | Whole proof of (1)–(13), free projection, root modules, all rectangular pencils, direct powers, consequences and comparisons. |
| [Tensor differences](#tensor-differences) | [Affiliated operations](../literature/Miy26/Yin_U004.md#miy26-u004) | AP18 Theorem 7.2.8, closed sums and products in each tracial algebra. |
| [Tensor differences](#tensor-differences) | [Tracial free products](../../literature/pdf/AP18.pdf#page=77) | Undated draft, §5.3, pp. 71–73, construction and normal trace-preserving inclusions for two factors. |
| [Tensor differences](#tensor-differences) | [Free projections](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface) | arXiv v2, Theorems 3.2 and 3.5(vii), invertibility of the expectation, shifted kernels and their trace identity. |
| [Tensor differences](#tensor-differences) | [Two-row formula](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Equation (4) and the common kernel calculation for the bounded rows over the scalar matrix base. |
| [Tensor differences](#tensor-differences) | [Hilbert–Schmidt centralizer](../literature/JZ19/Yin_U001.md#hilbert-schmidt-mechanism) | Journal pp. 522–526, right action, (24), Proposition 9.3, Corollary 9.4 and comparisons with Propositions 9.7 and 9.9. |
| [Tensor differences](#tensor-differences) | [Regularity](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Journal pp. 477–479, matrix regularity with positive definite involution, relative inverses and recursive closure. |
| [Tensor differences](#tensor-differences) | [Matrix images](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse equations, supports and finite coordinate systems. |
| [Tensor differences](#tensor-differences) | [Regular closure](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Equation (8) at the identity, with central pairings over a unital star subring. |
| [Tensor differences](#tensor-differences) | [Rank completion](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Equation (8), projection approximation, countable joins and meets. |
| [Tensor differences](#tensor-differences) | [Polynomial ranks](../../claims/Yin_C_A0022_v1.md#simultaneous-generic-rank-and-degeneration) | Complex-line bound and common denominator for affiliated rectangular coefficients. |
| [Tensor differences](#tensor-differences) | [Centralizer transfer](../../claims/Yin_C_A0419_v1.md#traces-against-a-fixed-unitary) | Integral coset matrices and the class-size factor. |
| [Tensor differences](#tensor-differences) | [Determinants](../../claims/Yin_C_A0451_v1.md#argument) | Equation (4) on the square of the centralizer and consequences of support for finite denominators, nilpotence and deletion. |
| [Tensor differences](#tensor-differences) | [Centralizer chains](../../claims/Yin_C_A0002_v1.md#statement) | Comparison with the earlier lower bound, index shift and unnormalized matrix amplification. |
| [Tensor differences](#tensor-differences) | [Windows](../../claims/Yin_C_A0411_v1.md#finite-windows-in-an-amenable-action) | Equation (8) specialized to cyclic Fourier windows and the weighted error bound. |
| [Tensor differences](#tensor-differences) | [Trace pairing](../../claims/Yin_C_A0450_v1.md#statement) | Comparison with the earlier test on diagonal group elements only. |
