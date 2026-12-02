---
author: Yin
---

# Independent review of the finite graph theorem at an arbitrary prime

## Review arrangement and inputs

This review was performed for Yin at 2026-12-02T08:33 UTC by a reviewing agent outside the substantive development of C377 v5.
The reviewer had independently reviewed the preceding fixed versions, including v4, but had not developed or repaired the general-prime proof.
The fixed [Yin_C_A0377_v5](../../claims/Yin_C_A0377_v5.md), its exact cited mathematical and source inputs, and the applicable rules were the inputs for this review.
No exploration draft, development dialogue, strategy summary or previous verdict about v5 was supplied or consulted.
No substantive repair was supplied.

The complete Statement, Argument, Source and limitation boundary and [candidate decision](../../claims/Yin_C_A0377_v5.md#decision-candidate-general-prime-finite-graphs) were inspected.
The [accepted v4 decision](../../claims/Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) and [R304 v4](Yin_R_A0304_v4.md#finite-graph-finding) are reused only for the named algebraic constructions and their actual source scope.
Their applicability was rechecked individually at the new prime; the old prime-three theorem is not assumed to establish the new result.
The congruence-group proof, general-parameter free embeddings and all prime-dependent target properties were checked directly.

The [JZ19 journal original](../../literature/pdf/JZ19.pdf), printed pp. 468 and 470 / PDF pp. 5 and 7, was read directly again for the arbitrary-prime statement and the complex marked-rank corollary.
[Mor15, Exercise 4.9#4](https://deductivepress.ca/IntroArithGrps-FINAL.pdf#page=92), printed p. 76 / PDF p. 92, was checked again in the primary source for the two-domain ping-pong attribution.
The previous direct DW13 and Ols15 inspections recorded in R304 v4 are reused at their exact normal-form, tree-action and introductory wreath-embedding scopes; none of those source statements has a prime parameter.
The original [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) retains its all-torsion-free-group quantifier and unnormalized trace.

## Review relationships

| Review | Relationship |
| --- | --- |
| [General-prime finding](#general-prime-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [General-prime finding](#general-prime-finding) | [Exact v5 statement](../../claims/Yin_C_A0377_v5.md#statement) | Every fixed prime including two, the whole ambient map and both incidence conditions, torsion-freeness, analytic tail separation and all finite complex matrix conclusions. |
| [General-prime finding](#general-prime-finding) | [Complete v5 argument](../../claims/Yin_C_A0377_v5.md#argument) | All new valuation and free-embedding arguments, every reused finite-graph interface, the full pullback maps, the whole targets and the marked-rank passage. |
| [General-prime finding](#general-prime-finding) | [Source and limitation boundary](../../claims/Yin_C_A0377_v5.md#source-and-limitation-boundary) | DW13/Ols15 reuse, Mor15 attribution, the general-prime JZ19 statement, source-proof limits, the two-adic depth and original-Task boundaries. |
| [General-prime finding](#general-prime-finding) | [Declared v4 dependency](../../claims/Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Only the named quotient, reduced-loop, specific free-kernel, wreath, pullback and trace-convention interfaces, with their actual algebraic hypotheses checked at the new prime. |
| [General-prime finding](#general-prime-finding) | [v4 quotient construction](../../claims/Yin_C_A0377_v4.md#quotient-graphs-and-the-equality-of-edge-kernels) | Normal ambient kernels and the whole compatible map suffice for equal edge kernels and the two quotient homomorphisms; no odd-prime condition is used. |
| [General-prime finding](#general-prime-finding) | [v4 reduced-loop construction](../../claims/Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) | Cofinality, relative closedness at each incidence and normal form preserve every finite reduced based loop on a tail at the new prime. |
| [General-prime finding](#general-prime-finding) | [v4 specific free kernel](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | Vertex injectivity of the finite quotient map, the free tree action and the finite quotient graph give finite rank for the actual kernel. |
| [General-prime finding](#general-prime-finding) | [v4 wreath convention](../../claims/Yin_C_A0377_v4.md#a-wreath-embedding-with-a-fixed-action-convention) | The same action, section cocycle and injectivity calculation hold for arbitrary finite quotients, including nonabelian two-groups. |
| [General-prime finding](#general-prime-finding) | [v4 pullback construction](../../claims/Yin_C_A0377_v4.md#pullback-to-the-original-ambient-group) | The two whole-group maps and faithful coordinatewise embedding apply with the newly proved K_p and the actual new finite-rank kernel. |
| [General-prime finding](#general-prime-finding) | [v4 rank convention](../../claims/Yin_C_A0377_v4.md#all-complex-coefficients-and-regular-ranks) | Left/right regular-rank comparison and unnormalized matrix trace, with arbitrary complex coefficients retained. |
| [General-prime finding](#general-prime-finding) | [Existing independent v4 finding](Yin_R_A0304_v4.md#finite-graph-finding) | Reuse of the preceding named algebraic and convention checks and their source-inspection limits; no automatic transfer of the v4 theorem to v5. |
| [General-prime finding](#general-prime-finding) | [Declared JZ19 dependency](../literature/JZ19/Yin_U001.md#jz19-u001) | Corollaries 1.2(4) and 1.4 with their actual discrete-group, subgroup, coefficient and proof-inspection boundaries. |
| [General-prime finding](#general-prime-finding) | [General-prime analytic input](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Torsion-free p-adic analytic pro-p groups for any prime, including two, and their torsion-free discrete subgroups. |
| [General-prime finding](#general-prime-finding) | [Complex marked-rank input](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Fixed complex word matrices through sofic marked groups, without a p-adic scalar or odd-prime condition. |
| [General-prime finding](#general-prime-finding) | [Original contract](../../tasks/Yin_T_A0001_v1.md#contract) | Preservation of all original quantifiers and trace normalization; the general-prime graph class does not complete the original Task. |

<a id="general-prime-finding"></a>
## Finding: the general-prime finite graph theorem is proved

No unresolved mathematical gap was found in the complete v5 proof, with its precise established external inputs accepted at the recorded scopes.
The construction proves every conclusion for each fixed prime \(p\), including \(p=2\).
The following checks establish the new arguments and the full dependency chain.

### Congruence groups and exact valuation increases

For the selected depth \(a\), multiplication and the convergent geometric inverse series make \(K_p=I+p^aM_2(\mathbb Z_p)\) a subgroup of \(\mathrm{GL}_2(\mathbb Q_p)\).
All its matrices have unit determinant modulo \(p\).
It is a compact open matrix ball in that analytic group.
Conjugation by an element of \(K_p\) preserves the integral matrix algebra and hence every congruence subgroup \(K_{p,j}\).
The map from the \(j\)-th congruence layer to \(M_2(\mathbb F_p)\) is onto, has kernel \(K_{p,j+1}\), and is additive because \(2j\ge j+1\).
Thus the successive quotients give finite \(p\)-group congruence quotients with a separating neighborhood basis.

Write a nonidentity element as \(g=I+p^jC\), where \(j\ge a\) and some entry of \(C\) is a unit.
The leading term in \(g^p-I\) has valuation exactly \(j+1\).
For \(2\le k\le p-1\), the middle terms are divisible entrywise by \(p^{1+jk}\), and \(1+jk\ge j+2\).
The last term is divisible by \(p^{jp}\).
For odd \(p\), \(jp\ge j+2\) holds already at \(j=1\); for \(p=2\), it holds at \(j\ge2\).
Consequently every higher term is divisible by \(p^{j+2}\), whereas the leading coefficient after division by \(p^{j+1}\) is \(C\) modulo \(p\).
Cancellation cannot raise its minimum entry valuation, proving (P7).
These are divisibility bounds, so zero higher matrix powers cause no exception.

For a positive exponent \(m\) prime to \(p\), the leading coefficient is \(mC\), still nonzero modulo \(p\), and every higher term is divisible by \(p^{j+1}\).
This proves (P8).
Applying the prime-to-\(p\) step and then iterating the \(p\)-power step proves \(v_p(g^{p^rm}-I)=j+r\) for every positive exponent.
The iterated leading matrix remains nonzero modulo \(p\), so the argument does not assume the conclusion it proves.
This establishes torsion-freeness at all the asserted primes.

At \(p=2\), the auxiliary group is explicitly \(I+4M_2(\mathbb Z_2)\).
The displayed counterexample in the larger depth-one group is correct: \(-I=I+2(-I)\) has order two and does not belong to the depth-two group.
This boundary justifies the depth change and imposes no extra restriction on the given torsion-free ambient \(P\).

### The parameter-d free embeddings

The chosen integer \(d=p^a\) is at least three, including \(d=4\) at the prime two.
The two matrices in (P9) lie in \(K_p\).
For every nonzero integer power, the first sends the open unit interval to the specified outside domain.
For the second, the bound \(|dnz+1|\ge d|n||z|-1>|z|\) is valid at every finite point with \(|z|>1\), and its value at infinity is in the inside domain.
Thus the two disjoint domains satisfy (P10) for positive and negative powers.

An alternating word with equal end generators moves the opposite domain to a disjoint domain.
For unequal end generators, conjugation by a nonzero power of the first generator can avoid cancellation with the initial block and produces equal end generators.
The pure-power case is also nontrivial.
This checks every reduced word and the exact two-domain principle attributed to Mor15.
The argument proves freeness over the integers; injectivity of \(\mathbb Z\to\mathbb Z_p\) then preserves nonidentity of each evaluated word.
No reduction modulo \(p\) is mistaken for a faithful representation.

Expanding a reduced block word in the elements \(U^iLU^{-i}\) leaves nonzero powers of \(L\) and nonzero intervening powers of \(U\) for distinct adjacent indices.
It is a nonempty reduced word in \(U,L\).
This verifies a faithful embedding of every finite free rank into this particular \(K_p\), and the trivial group supplies rank zero.
The new proof is not merely the old prime-three embedding relabeled.

### All finite-graph interfaces at the new prime

A compact \(p\)-adic analytic manifold has a countable neighborhood basis, so the decreasing cofinal normal sequence exists exactly as required.
Its quotients are now finite \(p\)-groups.
The v4 edge-kernel argument uses conjugacy under the actual stable-letter images and normality of those ambient kernels.
It therefore gives the same common \(N_{e,l}\), injective finite edge maps, surjection \(\gamma_l\), vertex-injective \(\pi_l\), and equality \(\pi_l\gamma_l=q_l\phi\).
No step uses odd order or the number three.

The reduced-loop argument uses \(\bigcap_l HP_l=\overline H^{\,P}\) and the two incident relative-closedness conditions.
Every reduced based loop has only finitely many forbidden inverse-edge pinches, and their exclusions survive on one common tail.
The fixed maximal-tree/path correspondence makes a nonempty reduced loop nontrivial in the quotient fundamental group, while a length-zero label is detected by vertex injectivity.
Thus (P12) holds for all nonidentity elements, not a bounded family of words.

The particular kernel \(F_l=\ker\pi_l\) meets every conjugate vertex stabilizer trivially and acts freely on the Bass--Serre tree without inversion.
The free-action theorem has no prime condition.
Its index is the finite number \(|I_l|\); every original orbit splits into at most that many kernel orbits, so the quotient graph is finite and yields a finite free basis.
The kernel used in the cocycle is therefore exactly the finite-rank group that can be embedded in the newly proved \(K_p\).
No finite generation of an original edge group, torsion-freeness of \(\Gamma_l\), or replacement by another free subgroup is needed.

The reused DW13 statements concern arbitrary groups, normal forms and tree actions.
Their hypotheses do not change when the finite vertex groups have even order.
This verifies the applicability of the named v4 normal-form and kernel arguments to all fixed primes.

### Cocycle, pullback and the full analytic targets

The v4 cocycle is a group identity valid for every finite quotient:
\(c_g(q)\in F_l\), \(\beta_r\beta_s=\beta_{rs}\), and \(c_{gh}(q)=c_g(q)c_h(q\pi_l(g))\).
The order of the factors and the right shift are unchanged.
These equalities remain valid for nonabelian two-groups, and injectivity still follows from the quotient coordinate and \(c_g(1)=g\) when \(\pi_l(g)=1\).
No extension splitting or odd-order theorem is used.
The Ols15 attribution is reused only for this standard embedding and its actual convention boundary.

The compatibility equality puts \((\gamma_l(x),\phi(x))\) in the stated fiber product for every \(x\).
On that fiber product, \(q_l(u)=\pi_l(g)\), so the verified cocycle is precisely the multiplication rule for the new target.
The coordinatewise \(\psi_l\) respects products and permutations.
If the second map in (P16) is trivial, then \(u=1\), then \(g\in F_l\), and then its identity coordinate \(\psi_l(g)\) forces \(g=1\).
This proves the whole pullback embedding.
Together with (P12), it establishes tail separation even for mixed words killed by \(\phi\).

The open subgroup \(P'_l\) is compact, torsion-free, \(p\)-adic analytic and pro-\(p\).
The target is the finite product manifold \(K_p^{I_l}\times P'_l\), with analytic multiplication and inversion because the action is a locally constant coordinate permutation.
For \(h\ge l\), the subgroup \(P_h\) lies in \(P_l\), is normal in \(P'_l\), and acts trivially on the base.
Together with normality and permutation invariance of \(K_{p,j}\), this verifies the quotient maps and exact normal kernels in (P18).
The quotients are finite \(p\)-groups, and these kernels form a separating product neighborhood basis.
These checks apply equally at depth \(j\ge2\) for \(p=2\).

A finite-order target element first has trivial \(P'_l\)-coordinate, then has every \(K_p\)-coordinate trivial.
Hence the entire target is torsion-free.
Tail separation into these targets then proves torsion-freeness of \(\Gamma\), in the same noncircular order as in v4.
The auxiliary depth change is fully propagated into the finite quotients and target construction.

### Arbitrary complex ranks and all quantifiers

JZ19 Corollary 1.2(4) states the result for torsion-free \(p\)-adic analytic pro-\(p\) groups without an odd-prime restriction.
Its discrete-group convention applies to each entire \(E_l\); the subgroup convention applies to \(\Lambda_l\), since both groups have finite-subgroup least common multiple one.
Consequently every finite complex matrix over the image group has integer regular rank.
The finite quotients (P18) separate image-group elements, proving residual finiteness and hence soficity.

The finite graph and finitely generated vertices provide one finite marking of \(\Gamma\), with no edge-generation assumption.
The homomorphisms preserve every relation, and tail separation preserves each nonrelation eventually; finite word balls therefore give marked convergence.
For each fixed finite complex matrix, a fixed word lift with unchanged coefficients satisfies exactly the hypotheses of JZ19 Corollary 1.4.
That theorem has no prime parameter and gives the asserted rank limit.
The image ranks lie in the same finite integer set from zero to \(\min(m,n)\), so convergence implies eventual equality to an integer.

The reused inverse-letter transpose comparison preserves the unnormalized sum of diagonal traces, giving kernel dimension \(n-\operatorname{rk}_\Gamma(M)\).
This verifies (P3) for all sizes and arbitrary complex coefficients and (P4) with a matrix-dependent threshold.
The prime is fixed throughout each construction and limit; no uniform threshold over different matrices, words or primes is asserted.
No complex coefficient is replaced by a \(p\)-adic scalar.

## Supported scope and external-proof limits

The complete new congruence and ping-pong arguments, every finite-graph interface and the full target-to-rank chain have been checked.
The earlier v4 review is reused only at its actual unchanged algebraic and convention scopes, with the new applications judged here.
Its DW13 and Ols15 source-inspection limits remain unchanged.
The Mor15 attribution was verified, while the parameter-\(d\) argument is supplied locally and reviewed directly.
The JZ19 corollaries are accepted established external inputs at their checked statements and applicability, with the source unit's existing qualifications and proof-inspection limits retained; no new full audit of JZ19 or FL06 is claimed.

The theorem includes the prime two and the rank-zero, trivial-edge, trivial-quotient and one-vertex boundaries of the construction.
It still requires the whole compatible ambient map and all incident relative-closedness conditions.
It is a theorem for the stated general-prime finite-graph class, not a resolution of the original all-torsion-free-group Task or of universal-localization and Tor questions.
No structural check, numerical computation or proof-assistant run supplies this mathematical verdict.
