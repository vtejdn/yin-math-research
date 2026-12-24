---
author: Yin
---
# Independent review of diagonal changes at a commuting substitution

## Finding

At 2026-12-24T02:01 UTC I found the full statement and argument of [C1541 v1 through its initial decision](../../claims/Yin_C_A1541_v1.md#decision-initial) correct.
I reviewed the proposal as an isolated agent for Yin with no role in its development.
I read the submission first, then checked the invoked mathematics and the relevant evidence for the prerequisites.
I received no proposer discussion, defense, strategy material or prior finding on this submission.

### Conditional ranks and the square comparison

For \(y\in L\), bimodularity gives \(E_M(y)\in Z(M)\), so trace duality gives \(E_L(m)=E_{Z(M)}(m)\) on \(M\).
Consequently \(E_L(B)\subseteq Z_0\) by approximation by finite sums of \(m h(N)\).
For each nonzero projection \(p\in Z_0\), the map \(m\mapsto pm\) is a normal unital representation into \(pAp\) with image \(pM\).
Its possible kernel causes no problem since C1512 uses the normalized trace on that image.
Independent Haar coordinates avoid every proper polynomial zero set by successive one-variable integration.
Thus each prefix rank at \(pN\) is bounded by the corresponding Haar rank, and multiplying back by \(\tau(p)\) restores the original weights.
The deficits on \(p\) and \(1-p\) add to zero by the maximum rank assumption on that prefix.
Both vanish.

For a difference \(h\in M\) of integrated Haar support traces this gives, on the row side,
\[
  \tau(p\operatorname{Tr}E_i)=\tau(ph)
       =\tau(E_M(p)h)=\tau(pE_{Z(M)}(h)).
\]
Here C1539 applies because \(p\) is central in \(B\).
Testing on central projections of \(M\) identifies the last coefficient with \(\rho_i\), and all projections in \(Z_0\) then determine the expectation onto \(L\).
The column argument uses the initial supports with the same trace weights.
This proves (2) without independence between \(M\) and \(N\).

C1505 (6) on a rescaled contraction bounds the Brown support of \(S_i\) by its norm disk, including the trivial zero case.
Thus the normal coordinates and \(Q_i\) of C1510 are bounded.
For an approximation error \(b-b'\) in \(B\), the compressed commutator has trace square norm at most \(2\|Q_i\|\|b-b'\|_2\), uniformly in the flag.
This extends commutation modulo the C1508 ideal from products \(m h(N)\) to all entries of the selected projections and the polar part.
The remainders also commute with one another modulo the ideal since the \(S_i\) commute there and the \(N_i\) are central there.
After expansion, each term containing a remainder therefore admits the repeated diagonal \(Q_i\) as a left factor modulo the matrix ideal.
It commutes in the quotient with the remaining product and the other summands, exactly the two commutations required for C1508 (3).

By C1539 the polar part identifies \(F\) with \(E\).
At \(N\) the resulting square operator is injective and positive, so its Brown law has no atom at zero even if its logarithm is \(-\infty\).
The term removals and finite compression at every scalar shift preserve this law.
An invariant kernel would contribute its trace as an atom by HS07.
This yields full rank for both square operators in (3), hence rank \(r\) on their \(F\) corners.
The compression fixes the coefficients and preserves products of the triangular entries, so \(d_m(S)\) is another commuting substitution.
C1512 bounds both full rectangular ranks by \(r\), proving equality.

### Changes of basis and limiting volumes

Finite logarithm makes each modulus \(X\) a unit of the logarithmic ring.
The range projections of \(Xa_l\) increase to the identity and have trace \(\tau(a_l)\).
Projecting the dense range onto the successive difference kills \(Xa_{l-1}\), giving the stated dense block map.
Equality of the input and output traces makes each polar isometry full on that block, and their sum is unitary in \(L\).
The triangular inverse and compression rules apply separately with each flag held fixed.
Every projection in \(M\) commutes with the factors and flag, so the same full logarithm identity on each such corner gives (4) by linearity and norm approximation.

The scalar inequality \(\log^+(t/s)\le\tfrac12\log(1+t^2/s^2)\) for \(s>0\) gives the first step of (5).
The upper bound decreases to zero since \(\log X\) is integrable.
On \(s<t^2\) for \(0<t<1\), one has \(-\log s\le 2\log^+(t/s)\), so the estimate also controls the entire negative tail uniformly.
For a fixed matrix projection over \(B\), every approximant using an earlier flag commutes with all later \(H_m\), and the uniform norm bound controls the error in trace square norm.
Moving the projections in each power of \(H_m^*H_m\) thus costs a trace error tending to zero.
With inherited corner traces the constant term agrees too.
For the clipped logarithm, the error on the full algebra is at most the matrix size times (5), since the excess is positive and \(0\le p\le I\).
Taking the upper limit first at fixed clipping and then removing it proves the first bound of (6).
C1532 (3) on the repeated diagonal converts the complementary bound to the second one with the indicated sign.
This step requires no uniform operator norm bound on the inverses.
Truncation in \(L^1\) justifies (2) against each logarithm, and (4) then gives the claimed block pairings.

### Final inequality and source scope

The two discarded unitary factors act on the outside of \(Y_m\), including the adjoint unitary on the right after inversion.
The rank of its diagonal compression is unchanged because the diagonal factors are units and the middle factor has rank \(r\).
Zero padding preserves \(J_t\) in the summed trace convention.
Adding \(r\log t\) integrates \(\tfrac12\log(s^2+t^2)\) over the positive spectrum only, with an integrable upper bound for \(t\le1\).
The comparison therefore persists at the omitted logarithm.

The product through \(E R_m^{-1}\) and \(K_m F\) and all its consecutive subproducts have rank \(r\).
The middle contraction in C1523 (2) still has full rank between the two supports for affiliated factors, by the rank of the product.
HS07 multiplicativity on the identified corner applies to the transported factors with finite positive logarithmic parts, including a possible zero determinant.
The outside volumes are finite by the unit restriction argument in C1532.
After (6) their upper bounds have the negative output and positive input signs, giving precisely (1) upon rearrangement.
If the normal compressed logarithm is \(-\infty\), the lower bound is automatic.
For \(r=0\) all selected projections and omitted logarithms vanish.
Scalar conditional means give the ordinary prefix increments by trace duality.
For the introductory observation, \(C=E_{12}\) and \(D=G=\operatorname{diag}(1,e^a)\) over the scalars lower the omitted logarithm from zero to \(-a\) for \(a>0\).

The cited interfaces suffice at their recorded scope.
In particular HS07 Lemma 2.3, Propositions 2.5–2.6, Theorem 2.7 and Proposition 2.24 cover the logarithmic ring, potentials and invariant corners under the stated finite tracial conventions.
I checked their use against the source units below and found no outstanding source issue.
This finding covers C1541 and its uses of the prerequisites, without a fresh audit of the original source proofs, the entire prerequisite chain or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1541 statement](../../claims/Yin_C_A1541_v1.md#statement) | All hypotheses, rank equality, bound (1) and scalar conditional means. |
| [Finding](#finding) | [C1541 argument](../../claims/Yin_C_A1541_v1.md#argument) | Whole proof including (2)–(6), the affiliated product comparison and all limiting steps. |
| [Finding](#finding) | [C1505](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Norm disk bound from (6) in the argument. |
| [Finding](#finding) | [C1508](../../claims/Yin_C_A1508_v1.md#decision-reviewed-triangular-ideal) | Inverse closure, diagonal homomorphism, (1)–(3), centrality and matrix amplification. |
| [Finding](#finding) | [C1510](../../claims/Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Common refining flags, normal generators with the Brown marginals and triangular remainders in (3). |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Independent Haar ranks and upper bounds at commuting substitutions, also for the corner coefficient images. |
| [Finding](#finding) | [C1523](../../claims/Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Equal-rank product argument (2) and its extension in C1541 to logarithmically integrable factors. |
| [Finding](#finding) | [C1532](../../claims/Yin_C_A1532_v1.md#decision-reviewed-boundary-logarithm) | Finite volumes on restrictions of units and the complementary inverse adjoint identity (3). |
| [Finding](#finding) | [C1539](../../claims/Yin_C_A1539_v1.md#decision-reviewed-ordered-selection) | Ordered supports, selected full rank and central cuts in (1). |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring, unit criterion and multiplicativity on matrices and nonzero corners. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potentials, invariant corner weights and the kernel atom argument. |
