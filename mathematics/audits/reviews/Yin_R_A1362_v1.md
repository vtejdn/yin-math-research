---
author: Yin
---
# Integral detection of trace denominators and permutation coverings

## Finding

At 2026-12-23T12:08 UTC I concluded that the proof of [C1406 v1](../../claims/Yin_C_A1406_v1.md#decision-initial) establishes (1), (2) and the stated applications.
I independently inspected the entire proposal through its initial decision of 2026-12-23T12:06 UTC in a separate agent context for Yin.
I had no part in developing the proof and received no proposer discussion, defense or earlier review of this submission.
I used its mathematical prerequisites and the applicable review rules.
The rank application retains the hypothesis on the model for proper actions, with the graph action supplying assembly surjectivity and the projection interpretation of ranks.

### The integral lattice

In (3), convolution sums the intermediate weights \(b(h^{-1}x)^2\) to one, and equivariance transports the intermediate map to \(x\).
In the triple product the three group indices are \(h,h^{-1}k,k^{-1}g\), giving exactly the displayed compression formula.
The local embeddings need only be defined near the support of \(b\), since every use of one is weighted there.
Properness gives locally finite sums and compactness of the quotient bounds equivariant endomorphisms in the uniform norm.
The identity coefficient detects each endomorphism wherever \(b>0\), hence everywhere by translation.
This proves closedness via the endomorphism algebra and verifies the corner identification by density.

An irreducible representation evaluates central quotient functions at one orbit.
Compact approximation off that orbit and exactness of the full crossed product justify the quotient used in the proof.
In coset coordinates, after transport to a common fiber and removal of the embeddings, the matrix between sheets \(s,t\) is
\[
        b(s)b(t)\sum_{h\in H} W_x(h)\otimes\rho(h).
\]
The sum is \(|H|\) times the invariant projection and \(|H|\sum_s b(s)^2=1\).
The invariant space has dimension the multiplicity of \(\rho^*\) in \(W_x\), positive for every block.
This verifies fullness, including the normalization at nontrivial stabilizers.
The local averaged embeddings into sums of \(W\) remain injective near their chosen orbits and combine in separate summands over a finite quotient cover.
The corner identification carries projections and partial isometries to bundle summands and their isometric identifications.
Tensoring with the full corner module sends a summand to its projection over the ambient matrix algebra, so the resulting integral isomorphism is indeed \(E\mapsto[p_E]\).

On the descended section module, left multiplication by the cutoff places each coefficient over the support of \(b\).
Applying \(i_x^E\) there intertwines this action with \(p_E\) by (3), preserves the crossed inner products and has inverse on the range given by the adjoints.
Full descent followed by the counit therefore gives the \(I_X\) pairing with \(E\cap x\).
The cell ideals in every dimension are Morita equivalent to suspensions of finite sums of matrix algebras.
The finite skeletal extensions give separability, bootstrap membership and finite generation.
For scalar second variable the degree-zero homomorphism term of the universal coefficient theorem is precisely \(\operatorname{Hom}(K_0(D_X),\mathbb Z)\).
All these functionals occur by dual Green–Julg, so applying them to \(a e_X\) tests every coordinate in a basis modulo torsion.
The trace identity of C1403 then gives both implications in (1).

### The permutation estimate

On the Sylow cover the composite of pullback and direct image multiplies by a class of rank prime to \(p\) on each component.
The rank-zero ideal is nilpotent by the multiplicative skeletal filtration, proving localized injectivity.
After splitting into orbits, a chain of successive maximal subgroups gives cyclic covers because maximal subgroups of a finite \(p\)-group are normal of index \(p\).
All intermediate bases retain the dimension bound.
Additivity and composition of direct images preserve the same annihilator throughout the tower.

For a cyclic step the line difference has filtration at least two, hence \(x^{m+1}=0\).
In degree \(j\) each monomial of the geometric inverse uses the coefficient \(1/p\) at most \(\lfloor j/(p-1)\rfloor\) times.
Writing \(b=p^{\lfloor m/(p-1)\rfloor}\), the truncated polynomial \(b f^{-1}\) is integral with constant term \(b\).
Its product with \(p f\) is \(bp\) modulo \(t^{m+1}\) over the integers.
Since \(x\rho=0\), evaluation gives \(b\rho=bp\) without dividing a torsion class.
This also covers \(m=0\) and \(p=2\).

### The relative construction

At each representative edge both endpoint sets restrict to free sets of the same size, even if the endpoints lie in one orbit.
Independent equivariant identifications along the edges give the required covering, with vertices alone in dimension zero.
For general \(V\), projection from the large double mapping cylinder is an underlying homotopy equivalence and is the identity on every nontrivial fixed set.
The relative extension argument on each stabilizer's fixed pair thus supplies the map back.
The projection and inclusion in the diagram are cellular for the product cell structures.
After cellular approximation only cylinder cells over dimensions at most \(n-1\) are needed.
Compact representative disks meet finitely many cells, and adjoining their faces and attaching images gives the asserted finite diagram.
Empty free pieces cause no obstruction.
Pullback from this diagram preserves the normalized regular characters by restriction to subgroups.

The permutation class divided by \(d\) has idempotent fibers.
Its defect belongs both to the nilpotent kernel of restriction to vertices and to an image of the product of fields \(R(D)_{\mathbb Q}\).
That image is reduced, proving (5).
The join of \(2m+1\) nonempty discrete sets has dimension \(2m\) and connectivity at least \(2m-1\).
Indeed each further join attaches cones along the preceding space, and collapsing one cone gives a wedge of suspensions.
This gives the required extension over the free \(D\)-cells of \((P|_T)/G\) since \(n-1\le 2m\).
The join has vanishing rational odd cohomology, including the discrete case, so the nonequivariant relative lift is rationally zero by the cone sequence.
Free frame descent on the doubled pair recovers \(w\), whose pullback with only the \(G\)-action is rationally zero because the coned map is \(G\)-invariant.

Set \(z=w^2+bd\,w\) rationally.
Its absolute image on \(V\) is \(b^2([U]^2-d[U])=0\), and \(N\) retracts onto \(V\).
Thus \(z=\delta y\) for a boundary class \(y\) on \(T\).
If \(L\) is the bundle of functions on the frame fibers, direct image of the zero pullback gives \(Lz=0\).
On the free boundary, \(L\) descends to a bundle trivialized by a finite covering, so cohomological transfer and the rational Chern character give \([L|_T]=d!\).
Module linearity yields \(0=Lz=\delta(d!\,y)=d!\,z\).
This cancellation takes place only over \(\mathbb Q\), leaving the localized integral lift unchanged.
Excision and passage to the absolute ring now give the idempotent \(1+w_Z/(bd)\) with the required fibers, so \(bd\,e_Z\) is integral at \(p\).
Combining the local multipliers with C1403 at primes outside \(d\) gives (2).

Restriction to finite invariant subcomplexes preserves the covering hypothesis by intersection with \(V\).
The same integer therefore works in the assembly colimit and, under the additional graph hypothesis, for the indicated row families with a common exponential moment and for finite supports.
If \(m<p-1\) at all primes dividing \(d=\ell(G)\), the product contributes one and finite subgroup averages force divisibility by \(d\).
For \(d=1\) the product is empty and the bound is one.

### Source scope

I found the cited sources adequate at the uses below.
I checked the statements and hypotheses in the cited editions, including the full corner modules in [Blackadar, II.7.6.5–7](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=169) and free descent in [Lück and Oliver, Lemma 3.5](../../literature/pdf/LO01.pdf#page=15).
After forming my findings I checked the applicable coverage of [R1360](Yin_R_A1360_v1.md#finding), [R1122](Yin_R_A1122_v1.md#finding) and [R1125](Yin_R_A1125_v1.md#finding) for the established prerequisites.
I did not re-audit the entire proofs of those prerequisites or of the external theorems.
This review covers the Claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1406_v1.md#statement) | Both directions of (1), both hypotheses for (2), assembly, ranks and the sharp special case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1406_v1.md#argument) | Whole proof including (3)–(5), the integral pairing, finite reduction, relative lift and transfer. |
| [Finding](#finding) | [C1403](../../claims/Yin_C_A1403_v1.md#decision-reviewed-assembly-bound) | Fiber uniqueness, nilpotence, trace pairing, prime support, colimit and graph rank consequences. |
| [Finding](#finding) | [C1171](../../claims/Yin_C_A1171_v1.md#decision-reviewed-character-test) | Section correspondence, cutoff normalization in (5), dual Green–Julg and orbit blocks. |
| [Finding](#finding) | [C1173](../../claims/Yin_C_A1173_v1.md#decision-reviewed-cyclic-tests) | Skeletal extensions, bootstrap induction, integral evaluation and the counit description. |
| [Finding](#finding) | [Bla06](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=445) | V.1.5.4–8 for the bootstrap class, product pairing and universal coefficient surjection. |
| [Finding](#finding) | [LO01](../../literature/pdf/LO01.pdf#page=12) | Corollary 2.8, Definition 3.1, Theorem 3.2 and Lemma 3.5 for regular fibers, doubles, excision, module exactness and descent. |
| [Finding](#finding) | [LO01b](../literature/LO01b/readme.md#yin) | Theorem 5.5 for the trivial group on the join and the finite boundary quotient. |
| [Finding](#finding) | [Lan15](../../literature/pdf/Lan15.pdf#page=3) | Lemmas 2.1–2.2 and Propositions 4.2 and 4.7 for full descent, cutoff and dual Green–Julg. |
