---
author: Yin
---

# Independent review of the simultaneous determinant and rank bounds for a nonsofic group

## Finding

At 2026-12-14T04:33 UTC I completed the independent mathematical review for Yin of the [open C559 v1 candidate](../../claims/Yin_C_A0559_v1.md#decision-initial) dated 2026-12-14T04:18 UTC, unfiltered Git blob `ae6da64b0497dba3493586425c414792cdfada0b`.
I worked in a separate agent context and took no part in developing the proof.
I received the candidate locator and hash, the scope and the necessary input references without the development dialogue or a proposed conclusion.
I formed my first findings from the candidate, the questions, the mathematical inputs and the relevant source passages before consulting prior project proof reviews or a sample review.
I then compared the inputs with the findings cited below and used the existing independent coverage of unchanged supporting results at the indicated scopes.

**Mathematical finding.**
The whole argument establishes (1), the division ring conclusion, both product assertions, the alternatives for the word problem and the effective separation by one finite presentation and one word.
In particular the low group is a quotient detecting that word, while the examples of prescribed degree are obtained by embedding a direct product.
I found no remaining mathematical gap at the stated external-input scope.

### From the machine to a permutation test

I checked [C495 v1](../../claims/Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) against [BCV24, arXiv v1, Theorem 2.31](../../literature/pdf/BCV24.pdf#page=20), its strategy and encoding conventions and the [threshold inspection](../literature/BCV24/Yin_U001.md#bcv24-u001).
The level-five sampler has a finite uniform seed by Remark 4.32 on p. 103.
Its marginals, length computations and constraint processor supply the actual finite lists, with rejection represented by the single equation on the constant bit.
On a loop the two answers come from the same measurement and the coefficients of a repeated bit add modulo two.
The commutation on each sampled edge and faithfulness of the matrix trace annihilate losing joint projections in the perfect strategy.
The readable diagonal signs of each basis vector thus select equations holding on it simultaneously, and the two signed copies have a central free flip.

Conversely, after doubling if needed, the complement of the two-cycles of \(J\) has even cardinality and vanishing relative size.
Pair it and repair each question on the complement of its good elementary abelian orbits.
Indeed the entire multiplication table at a point gives the table at each translate by associating a triple of elements there.
Within these orbits the condition that each readable bit fixes the point or acts as \(J\) is invariant by commutativity.
The repairs share only \(J\), and fixed word paths through the changed points cost vanishing weight.
On the antisymmetric space the readable projections \(P,Q\) are diagonal.
For the two parity products \(U,V\), commutation of \(Q\) with \(V\) and cyclicity give \(\tau(PUQV)=\tau(QPUV)\).
The signed product fixes the difference vector of each selected pair containing a passing point.
Thus the signed expectation differs from the assignment probability by at most twice the fraction of exceptional pairs.
Half the difference measures the joint probability of this assignment and a violated equation.
The fixed finite union bound gives synchronous strategies of value tending to one.

For nonhalting it suffices to use the exclusion of any finite dimension reaching \(1/2\) in [BCV24, pp. 28–33](../../literature/pdf/BCV24.pdf#page=28).
Iteration in (11)–(12) forces the threshold dimension to be infinite, which implies a supremum at most \(1/2\).
I did not use the strict endpoint printed on p. 33.
I compared the [level-five form on pp. 104–105](../../literature/pdf/BCV24.pdf#page=104) and the estimates on pp. 94, 110, 129 and 202–203 with the source inspection and [R440](Yin_R_A0440_v1.md#from-machines-to-finite-permutation-tests).
The factor \(2^k(1-O_h(\sqrt{\epsilon_1}))\) and threshold \(1-O_h(\epsilon_1^{1/16})\) suffice in (225) for fixed sufficiently small \(\epsilon_1>0\).
Taking \(C\ge(2c_2/\epsilon_1)^{c_2}\) and retaining the power \(c_2^2c_3\) of \(n\lambda\) in \(c_3\epsilon_2^{-c_3}\) still permits the polynomial repetition count in (228).
I accept the underlying game and compression results at this scope.

### From sofic detection back to the machine

I inspected the complete constructions of [C556](../../claims/Yin_C_A0556_v1.md#argument), [C557](../../claims/Yin_C_A0557_v1.md#argument) and [C558](../../claims/Yin_C_A0558_v1.md#argument) at the respective unfiltered Git blobs `97788031a59148662a5d6c0ad24c5d99a6c4d21c`, `844bed2f1026384a7abf0253bf16d8987aacd9ef` and `5d53574a9a412600fad0a103262c748f4cf918ef`.
These match the inputs of [R500](Yin_R_A0500_v1.md#finding), [R501](Yin_R_A0501_v1.md#finding) and [R502](Yin_R_A0502_v1.md#finding).

In C557 the cross term \(uv'\) gives the positive commutator \(Z(d)\) at a matching pair of coordinates.
The order \(V,U,Z\) gives the unique collected normal form before the elementary group is added.
The action \((u,v)\mapsto(uh^{-1},hv)\) preserves the cross term.
This verifies the finite presentation used in C558 with [FV01, (26)](../../literature/pdf/FV01.pdf#page=30) and the finitely many additional conjugation relations.
For each finite-rank lattice, [EJZ10, Theorem 1.1](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) controls the elementary group and [Sha99, Theorem 2.1](../../literature/pdf/Sha99.pdf#page=9) controls each two-coordinate plane, including dual planes via the area form.
Projection off the invariant subspace of each plane is legitimate within its normalizing semidirect product.
The resulting uniform displacement bounds extend to the center by commutators and to the whole group by a bounded number of factors.
This gives property (T) for the images needed in C556, including those for a single central direction.

The generator edits of [AT26, Theorem 2.5](../../literature/pdf/AT26.pdf#page=4) preserve every fixed word test.
In [BJ26, Lemma 2.1](../../literature/pdf/BJ26.pdf#page=4) a composition costs at most the sum of the two defects by partial injectivity, and repair followed by representative choice costs at most \(2\eta_n\) in agreement.
The estimates apply uniformly to representatives of arbitrary powers on retained components.
For a smaller component \(D\) in C556, precomposition by \(Q_s\) preserves the uniform law on \(D\), while postcomposition by \(P_h\) preserves distances into the whole vertex set.
Thus (8) costs \(2b_D\) without requiring \(P_hD=D\).
Expansion on the agreement set then puts every \(q_D(s)\) within \(2b_D+(2c_D+\varepsilon_n)/\kappa\) of zero or one.
The errors tend uniformly to zero after discarding vanishing vertex weight.
The shifts below \(1/2\) are closed under addition and contain \(1\), so there is no loss proportional to the period.
The predominant larger component on \(D\) permits the two tests with its order and half-order, proving divisibility and equality of the exponents of two.
Pulling back a conjugate family permits both divisibilities.

For the commutator test I checked [C553 (4)–(5)](../../claims/Yin_C_A0553_v1.md#odd-roots-for-two-approximate-actions).
The forward and inverse majority choices give partial injections on smaller components.
Independent uniform \(i,i+h\) give the bound \(r_v(s)(1-r_v(s))\le e_v\) simultaneously in the sense of a common upper bound for every shift.
The small shifts contain \(2\), generating the odd cyclic group.
The same dichotomy for increments after completion within components transfers agreement of squares to agreement of first powers up to vanishing weight.
On the overlap of the odd components with their inverse images under \(x\) this would identify \(xj\) and \(jx\) on almost the whole overlap.
Sofic separation therefore leaves even orders on at least \(1/2-o(1)\) of the vertices.
If the smaller image is finite, an odd order would already put \(j\) in the subgroup generated by its square.

The conjugations in C557 carry the relevant subgroups onto one another because the column and linear factors are fixed.
Inverse dilation decrements a positive exponent by one while preserving its comparison threshold \(M\).
The event \(p_\alpha<M\) after transport agrees with \(p_\alpha\le M\) before transport, up to vanishing error.
Stationarity rules out positive ties and equality to positive \(q\).
The shear preserves \(q\) and transports \(a\) to \(a+j\), excluding the event that every \(p_\alpha\) is below \(q\) on the even part up to vanishing weight.
The unique maximizing pattern is therefore read by the subset sums.
The derived conjugation for the total sum uses both the \(U_i\) and \(Z\) relations.
This gives the color equations with \(ws\) at the source and \(w\) at the target, as required for a left action.
Completing the generator restrictions costs \(o(|Y_n|)\) also for inverse paths.
The positive relative size of \(Y_n\) thus retains every fixed word test for the actual image \(H_0\).

For each prescribed ball, coefficient reduction and degree truncation give a finite quotient of \(H_7\) detecting every nonidentity on that ball.
Such elements have no fixed points in its regular action.
The product fixed fractions consequently test exactly the diagonal image in C558, even if labels collapse in \(H_0\).
The infinite second image separates the named generators and their inverses.
The bound used for this quotient of the cover follows from [EJZ10, (6.6) and Theorem 6.9](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=39).
I also checked the [indexing correction](../literature/EJZ10/Yin_U001.md#ejz10-u001).
At block sizes \(2,2,3\) the printed ratio on p. 38 is one.
Ordering the subgroups as \(\Gamma_2,\Gamma_3,\Gamma_1\) in Corollary 3.3(b) puts \(1/\sqrt8\) on the first pair and gives \(\varepsilon_0^2=1/(2-1/\sqrt2)<64/81\).
With (6.4) this gives the required \(1/(6\sqrt{d_0+1})\) before the loss factor smaller than \(26\).

For [C493](../../claims/Yin_C_A0493_v1.md#argument), the pulled back colors obey the same tests and the extra coordinate costs no commutation errors.
The uniform groupoid comparisons of [AT26, §§3–4](../../literature/pdf/AT26.pdf#page=7) apply to the edited approximation and its centralizing permutations.
On a common source component the difference of two good rows is asymptotically uniform conditional on a nonzero difference of positive limiting mass \(p\).
The centered support indicator generates a representation of the diagonal image since its translates are bounded and each fixed relation holds asymptotically there.
Expansion excludes invariant vectors in that span.
The displacement estimate gives \(\kappa_*^2p(1-p)\le2p(2^{a_0}-1)/(2^{7a_0}-1)\), hence \(p>3/4\) if positive.
The resulting small-distance classes transport by partial bijections since each signed letter uses the same precomposition across rows.
One good witness per class suffices for all its prescribed paths.
Summing missing steps over class-size thresholds costs at most the arrows leaving the good set for each signed letter.
This yields a sequence of unweighted finite actions with vanishing error as checked also in [R435](Yin_R_A0435_v1.md#transport-and-separation-of-rows).
The recovered passing fractions force halting.

### The common positive model

In [C494](../../claims/Yin_C_A0494_v1.md#words-to-be-used-in-the-coloring-rules) the slot words isolate a single matrix unit, and commutation through a third index gives the product in the prescribed order.
The seven-block version has the same operations.
Specialization gives the coordinate additions, and pairing slots uses involutivity of each pullback in the perfect model.
Centrality of \(J\) preserves the constant difference across its free pairs.
Elementary additions act invertibly on the difference vector and change only their row block.
Thus the binary table gives an exact model for the same finite instance, with action through \(F(B)\times H_7\).
The choice of a sufficiently large even \(a_0\) is effective before any model size is known.

In the dyadic lattice of C557 the pattern indicators give the required sums and the doubling and shear are automorphisms.
The constant second coordinate puts \(2j\) in \(D_*\) and excludes both signs of \(j\).
No pinch occurs in any positive power of the commutator by [DW13, Proposition 3.3, Example 3.12 and Remark 3.13](../../literature/pdf/DW13--arxiv-v3.pdf#page=22).
The presentation (5) identifies \(J\) with the semidirect product (6), since the letter at a coset is well defined by centralization of \(B_*\).
For the triangular action a fixed left multiplication changes the lower entry by \(O(2^n)\) on the given exponent box and eventually respects its mesh.
The relative losses vanish in every one of the fixed finite number of coordinates.
In the kernel (7) each orbit of sites has the form \(B/m(B_*)\times K\).
A finite test fits in a common lattice stage where each of the relevant stabilizers in \(B_n\) has finite index.
The finite actions there and separating quotients of \(B_n,K\) retain all tested site translations and distinctions.
For \(K\) the free product construction uses disjoint regular orbits for the syllables of each factor.
Intersecting the translates of a separating normal subgroup of the free group under the finite action then preserves the whole table.
This proves local finite embeddability of the kernel.
On a Følner set the section factors cancel on common domains and any nonidentity moves the interior by its quotient or its kernel coordinate.
Thus \(J\) is sofic.

The map to \(E=(L/L')\times(\Lambda/\Lambda')\) is determined by the two reductions modulo three, independently of the model.
Finite order in the free product forces conjugacy into a factor, and the kernel of its projection to \(\Lambda/\Lambda'\) is torsion-free.
After projection to that free product and to the linear factor, torsion in \(J'\) is excluded by the two additive blocks, the center and the free kernel of (6).
Here the linear kernels have torsion-free constant matrices by the level-three calculation, and the first nonzero homogeneous correction in the free ring survives multiplication by each positive exponent.
In the graph presentation of \(J'\), the linear representatives commute with the added letters.
A pinch between two conjugated letters in the larger graph forces the same transversal representative by projection to \(\Lambda/\Lambda'\).
That representative preserves each incident subgroup, so there was already a pinch in the smaller graph.

The compact analytic groups \(U_d\) have elementary abelian successive congruence layers and a nonidentity of depth \(j\ge1\) has depth \(j+v_3(m)\) after the \(m\)-th power.
Thus [JZ19, Corollary 1.2(4)](../../literature/pdf/JZ19.pdf#page=5) applies to their underlying discrete groups.
The inversion of the group basis with transposed matrix indices and inverted labels gives the same summed trace for the right action in that source.
Truncated left concatenation on the empty word records a monomial of length \(i\) with factor \(3^i\), without colliding with other monomials.
Together with the [free group embeddings](../../claims/Yin_C_A0377_v5.md#every-finite-rank-free-group-embeds-in-this-congruence-group), the natural linear block and a block for \(H\le U_d\), this gives eventually separating homomorphisms on each finite marking of \((L'\times\Lambda')^l\times H\).
All images are residually finite by congruence reduction.
They inherit integral ranks and the common determinant bound zero, so C476 gives integral ranks in the limit.

In [C428](../../claims/Yin_C_A0428_v1.md#actions-on-finite-dimensional-spaces) the base is now torsion-free, sofic and has integral complex ranks.
The triangular representation detects the entire kernel \(N(D)^l\).
Its rational diagonal layers have finite image or dimension at most three, and \(H\) acts trivially.
I checked the passage from the graded domain of C426 and the Taylor ranks of C427 to this criterion with [R370](Yin_R_A0370_v1.md#unipotent-extensions).
Each nonzero coordinate ideal of the graded image contributes between \(h_{j-t}\) and \(h_j\) in degree \(j\) for a fixed shift \(t\), giving one unit in the normalized limit.
The affine result iterates on deleting a block because the new action is the tensor of the first layer with the dual of the tail.

For C557 (8), [C459 (2)](../../claims/Yin_C_A0459_v1.md#statement) applies to the sofic coefficient group \(B'(D)\times W_0\) and the trivial subgroup of the kernel of the site action, as in [R401](Yin_R_A0401_v1.md#direct-products-cardinalities-and-graph-groups).
That kernel acts trivially on \(B'(D)\) and has finite index in \(\Lambda'\).
For (9) the subgroup generated by each finite test has a finite orbit in a sufficiently large lattice stage.
Every conjugate stabilizer intersects the original subgroup in finite index by choosing a stage containing the conjugating element.
Thus [C417, parts 2–3](../../claims/Yin_C_A0417_v1.md#conclusions) give filtration equality at both incidences, using the normal core for finite index.
I checked the graph and amenable action applications with [R359](Yin_R_A0359_v1.md#rank-filtrations).
The two corner filtrations correspond under edge conjugation, and the subtracted trace in the graph maximum integrates exactly.
All edge regular closures are rank closed by integrality inherited from the current vertex product.
Thus (5) of C417 preserves the additive nullity group at each replacement of \(V'\) by \(J'\).
The remaining factors, including the finitely generated part of \(H\) needed on the support, constitute a torsion-free countable sofic \(W_0\) at each step.
The same \(J'\) works for all powers and all indicated factors.

The normalized section gives \(f_q(e)f_{q'}(\bar q^{-1}e)=f_{qq'}(e)\), with values in \(J'\).
The distinguished word projects trivially to \(E\), so its coordinate at the identity equals its surviving image.
Conversely all the coordinate equations give a homomorphism to the wreath product by the finite group \(E\) detecting the word.
For a sofic coefficient group the same permutation model on each coordinate with an additional regular action of \(E\) gives soficity.
The image is therefore a sofic quotient, so the converse already checked applies.
An empty pattern list forbids the perfect model and permits the inconsistent output.

### Effective determinant and rank constraints

The [polynomials of C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) vanish at zero.
Their decreasing coefficient bound and the nonpositive added terms from index \(M+1\) onward give monotone descent on the whole Gram interval.
The limit integrates to twice the omitted-zero logarithm, including value zero for a zero matrix.
The regular trace of a word in a power is the product of its coordinate identity bits.
In the product with a sofic group, replacing the labels by permutations leaves each term bounded by its absolute coefficient, so the original Gram interval still suffices despite the larger matrix size.
The trace divided by the number of sites converges on each fixed polynomial by the word tests, using actual adjoints in the approximating Gram matrix.
The order of taking a fixed polynomial limit and then imposing every inequality proves \(D(J\times H)\) from \(D(J)\).

For the rank tests, the negative part of the logarithm on the positive Gram spectrum has integral at most \(k\log M\).
The small positive mass is bounded by \(k\log M/(j\log2)\le 2kM/j\).
The remaining positive spectrum contributes at most \(k(1-2^{-j}/M)^n\) to \(t_n\).
Consequently the interval from \(k-t_n\) to \(k-t_n\) plus the right side of (3) always contains the rank.
This covers \(M=1\) and arbitrary nullity.
Choosing \(j\) first and then \(n\) makes the width arbitrarily small.
Testing intersection with \(e\mathbb Z\) at all pairs therefore detects exactly that lattice, and each individual test is rational on finitely many bits.

For a monic rational factor the minimum valuation of its coefficients at a prime is nonpositive.
The two minima add under multiplication by reduction of the scaled primitive factors, so both vanish for a monic integral product.
The common root bound follows by summing the geometric series of lower terms outside the stated radius.
This makes the factor search finite.
For a number field of degree \(e\), some integer combination of generators avoids the finitely many proper hyperplanes of coincident embeddings.
Scaling such a generator to integrality and clearing denominators puts the padded matrix in the claimed power basis.
Evaluation at the distinct roots is an invertible constant change of coordinates, preserving regular rank by polar decomposition.
By [C469, part 1](../../claims/Yin_C_A0469_v1.md#applying-the-kernel-test-to-scalar-restriction) the sum of ranks is exactly \(e\) times each rank.
In particular the test excludes a fractional individual rank even when the sum is integral.
I checked the kernel calculation with [R411](Yin_R_A0411_v1.md#kernel-determinants-and-arithmetic).
The triangular test contributes \(2\mathcal P(Y)+j\operatorname{tr}_E\log|V_E|\) and the lattice boxes with opposite deviations from the mean force equal embedding weights.
The unnormalized trace is essential here.

For [C476, parts 1 and 3](../../claims/Yin_C_A0476_v1.md#argument) I checked the specialization and convergence argument, including the summed estimates [C472](../../claims/Yin_C_A0472_v1.md#statement) and [C475](../../claims/Yin_C_A0475_v1.md#statement), against [R418](Yin_R_A0418_v1.md#finding).
Both estimates count each embedding and the same common denominator ideal.
A rank drop at independent parameters would give the loss in C476 (4) at every conjugate outside one rational hypersurface.
C472 makes the total loss larger than the bound of C475 after the latter has removed its field-dependent constants.
Scalar restriction along the finite separable extension then forces each sheet to attain its own supremum, which is approximated by algebraic evaluations.
For marked convergence the uniform small-mass estimate at fixed algebraic coefficients gives convergence of nullities.
The output interpolation points on a sheet can be fixed independently of the group, with error at most \(k(1-h_l/h_{l+c})\) in their average rank.
This tends to zero after the marked limit for each finite list.
Here the common logarithmic constant is zero throughout.
Thus the algebraic rank tests give exactly the complex conclusion on the determinant locus.

### Three-adic tuples and effective compactness

Writing each group element and its inverse as \(I+3Y\) with separate matrices over \(\mathbb Z_3\) gives precisely the tuples in \(U_d\) after imposing the inverse equations.
A nonzero matrix has at least one nonzero entry, so finitely many alternatives for the inequations suffice.
In a certificate with \(f(a)\ne0\), put \(b=v_3(f'(a))\).
The correction has valuation \(L>b\), so the derivative retains valuation \(b\) and the next nonzero correction has valuation at least \(2L-b>L\).
The integral iterates converge to a root with distance of valuation at least \(L\).
Factoring the difference of two powers shows that evaluating a rational polynomial \(g\) at this root changes its value by an element of valuation at least \(L+c(g)\).
This preserves integrality for each coordinate and nonvanishing for every inequation.
The zero polynomial imposes no precision requirement as a coordinate and cannot certify a nonzero value.
Divisibility over \(\mathbb Q\) suffices for the equations even if the enumerated \(f\) is reducible.
At a rational integer root all evaluations can be checked directly.

Conversely, a basis of algebraically independent coordinates of an actual solution leaves a finite separable extension in \(\mathbb Q_3\).
Scaling a primitive element to be integral leaves the extension unchanged.
The trivial extension permits \(F=X\) and no free parameters are needed if the solution is algebraic.
Clear the minimal polynomial denominators and retain the nonzero denominators of every coordinate and every divisibility identity.
Near the original values these finitely many denominators remain nonzero, the coefficient valuations are bounded below and the derivative and inequation valuations stay fixed and finite.
Integrality of the evaluated coordinates persists because \(\mathbb Z_3\) is open.
Truncations to integers therefore eventually give an exact root or make \(L\) large enough for every required estimate.
Clearing specialized coefficients of \(F\) by a three-adic unit does not change those valuations.
This proves both directions of the enumeration, including systems without inequations.

Each enumerated pattern is realized in an actual subgroup of some \(U_d\), and the finite word pattern of every tuple in any test occurs in the enumeration.
Congruence reduction makes these groups sofic, so the determinant hypothesis on each product follows already from the power tests.
Dovetailing the finite constraints over tuple lengths, dimensions, powers and matrices therefore excludes precisely the markings outside \(\mathcal K\) among normal subgroup codes.
No computable presentation of the extra factor is needed.

For a fixed \(e\) add the prescribed relators and the one negative bit.
A finite inconsistency is decidable on its finite support and compactness supplies one whenever \(\mathcal K_e\) is empty.
The program forms a description of \(M_e\) without running that machine.
At the program's own index, halting would force both emptiness and a member supplied by the positive case of C558, using [ES05, Theorem 5](../../literature/pdf/ES05.pdf#page=18) on all its sofic powers.
Thus the program diverges and the class is nonempty.
The negative case of C558 now excludes detection by **every** sofic quotient, independently of any rank or torsion condition on such a quotient.
This proves the separation for the same presentation and word obtained from the program index.

The trivial extra subgroup gives (1).
For an arbitrary group with the finite table property, embedding successive word balls including the products of their prefixes gives marked convergence on each finite generating tuple.
The identity and inverse tests are included, and injectivity keeps nonidentity words distinct from the identity.
Congruence reduction of the image of each finite table gives a local embedding into a finite group and hence soficity.
Keeping the other coordinates fixed gives marked convergence on the corresponding product with \(G^l\).
C476 transfers integer ranks because the approximating products all satisfy \(D\).
Right cosets preserve the regular trace on every finite support subgroup regardless of cardinality.
The column count minus rank is the kernel dimension.
For each torsion-free power the division criterion in [LL18, Theorem 2.3(3)](../../literature/pdf/LL18--arxiv-v3.pdf#page=10) therefore applies to the actual affiliated algebra.

### The two choices of word problem

At each stage the divergence requirement for the next oracle computation is effectively closed, since a finite halting transcript specifies a cylinder.
The finite preceding choices supply ordinary effective indices for the successive classes.
Emptiness is decidable by \(0'\) on these indices.
Keeping divergence when possible determines the jump, since otherwise the machine halts on every remaining member.
Interleaving bit choices yields a particular member computable in \(0'\) by nested compactness.
Its jump computes \(0'\) by machines ignoring their oracle, proving equality of degrees.

For the other degrees I checked [C466](../../claims/Yin_C_A0466_v1.md#word-problem-degrees) with [R410](Yin_R_A0410_v1.md#word-problem-degrees).
The shift preserves the bilinear cocycle of \(H_Y\), and the commutator with the \(j\)-th translate detects membership in \(Y\) for \(j>0\).
The reverse computation uses only finitely many such queries.
A period exceeding twice every relevant absolute difference and label preserves the directional rule on the tested table.
Reducing coefficients by a sufficiently large modulus then preserves distinctions.
A nontrivial finitely generated subgroup has a nonzero projection to the shift, to a first additive coordinate or to a central coordinate in that order.
One nontrivial factor projection gives the same conclusion for each power.
Thus each finitely generated subgroup of \(K^l\times H\) with finite abelianization projects trivially to \(H_Y^l\).
Its division ring property follows by subgroup restriction from \(G_0^l\times H\) when \(H\le U_d\).
[C513, part 1](../../claims/Yin_C_A0513_v1.md#the-rank-reduction), with the [induction reviewed in R456](Yin_R_A0456_v1.md#the-first-induction), applies over \(\mathbb C\).
It needs no soficity of \(G_0\).
The word problem of \(K\) has degree \(\deg_T Y\) because \(Y\) computes \(0'\) and hence the low marking.

Both uses of [the two shifts](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) preserve the required properties.
In the positive model of C558, soficity follows by projecting a finite table to finitely many coordinates and using a common approximation on each fixed interval of the shift.
For the degree construction the same coordinate projections give the determinant tests on unrestricted powers.
Compression on boxes of the shift quotient preserves the integral coefficients and the common norm bound.
Each fixed Gram polynomial has the correct trace on the interior, and the fraction at the boundary tends to zero.
Thus \(D\) holds on every power after adjoining the shifts.
For ranks keep \(H\le U_d\) unchanged in the finite projections, choosing at least one base coordinate.
The product bound with a sofic factor supplies the common zero constant for C476 even for the nonsofic construction.
Adjoin one cyclic factor at a time.
In [C509 (1)](../../claims/Yin_C_A0509_v1.md#ranks-on-the-interval) the nonnegative height convention makes the increments increasing, and the finite propagation bound gives \(\rho_n/n\rightarrow r\).
The increments thus converge to \(r\), as checked in [R452](Yin_R_A0452_v1.md#height-coordinates-and-rank).
Every section still has complex group-ring entries in the preceding kernel, so its integer rank differences have an integer limit.

The displacement \(2^i-1\) forces the two overlapping positions to be \(1,2^i\) by parity.
The inner commutator at that overlap has just the prescribed value at zero and is trivial elsewhere.
Hence all variables lie in a single copy and the substituted equations and inequality recover the original test in the reverse direction.
For the degree construction this embeds \(K\), retaining nonsoficity, while the finitely many interval endpoints suffice to compute the new word problem using that of \(K\).
Both constructions preserve torsion-freeness by projection to the shifts and restriction to the kernels.
Subgroup restriction preserves all the power and product conditions, and the finite table argument applies again to extend the extra factors.
A cyclic group is sofic, so the two generators are necessary.

### Source completeness and limits

The lifting calculation in the candidate is the strong form of Hensel's lemma, as in [Conrad, Theorem 4.1, p. 6](../../literature/pdf/ConND.pdf#page=6).
The phrase “simple-root form” in the provenance paragraph could suggest a unit derivative modulo three, which the proof does not assume.
I checked the stated valuation condition and the distance bound in that source.
For the polynomial and field arguments I checked [Hungerford, Lemmas III.6.11–13, pp. 162–163](../../literature/pdf/Hun74.pdf#page=188) on primitive products and [Proposition V.6.15(i), pp. 287–288](../../literature/pdf/Hun74.pdf#page=313) on finite separable extensions.
The low basis attribution agrees with [Hir14, Theorem 3.10](../../literature/pdf/Hir14--author.pdf#page=30).
The section and two-shift precedents are identified in [R499](Yin_R_A0499_v1.md#sources-and-limits-of-inspection).
These locators cover the attributions for the local calculations.

I found no unsupported source premise for the deductions reviewed here.
I accept the stated external results at their indicated uses, with the qualifications of the cited source inspections, including the [three-adic case of JZ19](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups).
I did not reprove the full literature results or repeat every underlying project audit.
The review verifies the algorithms mathematically without computing the presentation or a marking.
It gives no finite presentation or decidable word problem for the nonsofic group and no completion finding on [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0559_v1.md#decision-initial) | Open candidate of 2026-12-14T04:18 UTC, including the selected proof and input scopes. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0559_v1.md#statement) | Both bounds, division closure, all positive finite powers, both classes of extra factors, degrees and effective separation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0559_v1.md#argument) | Whole proof from the finite test through the effective conditions, three-adic recognition, diagonal program, low quotient and degree changes. |
| [Finding](#finding) | [C558](../../claims/Yin_C_A0558_v1.md#statement) | Both alternatives on two generators, including the common positive model with extra factors and the unrestricted sofic exclusion. |
| [Finding](#finding) | [C558 proof](../../claims/Yin_C_A0558_v1.md#argument) | Seven blocks, finite presentation, diagonal image, fixed finite quotient, one detected coordinate and two shifts. |
| [Finding](#finding) | [C557](../../claims/Yin_C_A0557_v1.md#argument) | Both coloring implications, sofic model, congruence kernel and product ranks at all incidences. |
| [Finding](#finding) | [C556](../../claims/Yin_C_A0556_v1.md#argument) | Uniform order comparison, exponent transport and commutator test on the same sequence. |
| [Finding](#finding) | [C495](../../claims/Yin_C_A0495_v1.md#a-computable-test-of-the-action-on-a-finite-set) | Finite game reduction, perfect strategy and converse by antisymmetric pairs. |
| [Finding](#finding) | [BCV24](../literature/BCV24/Yin_U001.md#bcv24-u001) | Effective game, perfect signed strategy and weak nonhalting threshold with the stated compression qualifications. |
| [Finding](#finding) | [EJZ10](../literature/EJZ10/Yin_U001.md#ejz10-u001) | Size-seven bound and permissible reordering in Corollary 3.3(b). |
| [Finding](#finding) | [C466](../../claims/Yin_C_A0466_v1.md#argument) | Polynomial majorants, compactness, low basis and the torsion-free groups encoding arbitrary degrees. |
| [Finding](#finding) | [C469](../../claims/Yin_C_A0469_v1.md#statement) | Part 1 for the equal summands after scalar restriction under the determinant bound. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#statement) | Parts 1 and 3 with common constant zero for coefficient transfer and marked convergence. |
| [Finding](#finding) | [Division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) for torsion-free groups and complex coefficients. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Part 1 applied to the extension with locally indicable quotient. |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) | Shift embedding and word problem reductions for the generated subgroup. |
| [Finding](#finding) | [C555 powers](../../claims/Yin_C_A0555_v1.md#the-determinant-family-and-changes-of-word-problem-degree) | Integral tests for unrestricted products and box compressions. |
| [Finding](#finding) | [C509](../../claims/Yin_C_A0509_v1.md#statement) | Formula (1) for ranks after adjoining each shift. |
| [Finding](#finding) | [C426](../../claims/Yin_C_A0426_v1.md#uniform-specialization-for-sparse-matrices) | Primitive element and power basis over a field of characteristic zero. |
| [Finding](#finding) | [Strong Hensel estimate](../../literature/pdf/ConND.pdf#page=6) | Theorem 4.1 for the valuation criterion and distance to a root at three. |
