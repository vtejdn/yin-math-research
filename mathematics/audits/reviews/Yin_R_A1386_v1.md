---
author: Yin
---
# Independent review of bar cycles with vertex heights

## Finding

At 2026-12-23T15:27 UTC I independently checked the full statement and argument of [C1430 v1 through its initial decision](../../claims/Yin_C_A1430_v1.md#decision-initial) dated 2026-12-23T15:25 UTC.
I was a separate reviewing agent with no role in developing the proof.
I read the fixed proposal and then its cited mathematical inputs at the scopes below, without proposer discussions, defenses or prior findings on the proposal.

**Mathematical conclusion.** The proof establishes the claim for every \(n\geq 0\), including detection modulo an arbitrary \(D\)-subbimodule under (2).
The following checks concern the chain operations and their passage to the ambient homology.

In the augmented resolution, choosing a left \(E\)-basis of the factors after \(R_H\) gives a free left \(R_H\)-module in each degree.
Prepending \(1\) also works on the augmentation target, and its face zero gives the identity while each later face cancels the corresponding old face followed by insertion.
This proves exactness before tensoring with the right module \(D_H\).
Extending bases on the appropriate sides over \(E\) gives the asserted inclusions of chains.
The argument needs no injection on homology.

At the cut in (5), the two moves across tensor signs use \(e h_v=h_v(h_v^{-1}e h_v)\) and \((h_v^{-1}e h_v)h_v^{-1}=h_v^{-1}e\).
Normalizing \(E\) is essential for the second move.
Away from the cut the balancing is unchanged or is that of (1).
Writing \(P_i'\) for the unsigned insertion at \(i\), faces before the cut lower the insertion index by one and faces after the inserted pair lower the old face index by one.
Each shift reverses the sign in the homotopy identity.
The two terms \(d_{i+1}P_i'\) and \(d_{i+1}P_{i+1}'\) both give the factor \(g_{i+1}h_{v_{i+1}}\) at the cut and have opposite signs.
The two surviving faces give the substituted tensor minus the original tensor after forgetting colors.
For \(n=0\) this is exactly \(a h_v\otimes h_v^{-1}b-a\otimes b\).
Nothing requires distinct colors.

Since \(J\) is normal, \(t\) normalizes \(R_J\) and its division closure.
Factoring off the lowest monomial leaves an invertible series by geometric inversion, with only finitely many contributions to each coefficient.
Under (2) the right fraction rule then embeds \(D_H\) in the series ring.
Multiplication by \(E\) on either side preserves degree, so all projections used in (3) respect balancing.
For fixed middle degrees the endpoint lower bounds cut out a finite interval of possible \(p\).
An internal product removes just the intermediate height.
The first face shifts \(p\) by \(\lambda_1\), and the last shifts \(q\) by \(\lambda_n\).
In particular for \(n=1\) the surviving heights are respectively \(p+\lambda_1\) and \(p\), as required by (4) applied to each face in degree zero.

In the common multiple calculation the product support lies in \([-d,m+d]\), so the right kernel has dimension at least \(m+1-2d>0\) for the stated \(m\).
The leading term of a product is nonzero for two nonzero factors, so neither coordinate of a nonzero solution vanishes.
Left multiplication by the unknowns gives the corresponding left vector space argument.
For nonzero \(a,b\), a common left multiple \(u a=v b\) yields \(a b^{-1}=u^{-1}v\).
Iteration thus permits simultaneous clearing on the two prescribed sides.
After forgetting the heights, multiplication by \(l_i\) and \(r_j\) shifts total degree by \(i+j\) in precisely that order of multiplication.
Each projected class of \(l z r\) would therefore belong to \(M\) if every projected class of \(z\) did.
Only the cleared chain needs to be recovered by summing its projections, and that sum is finite.
Multiplication by \(l^{-1}\) and \(r^{-1}\) in the ambient bimodule gives the contradiction.

**Source scope.** The checked Lin06 unit supplies the twisted homogeneous bases and the right fraction convention.
The JZLA20 unit states the cyclic condition in the definition of Hughes freeness for finitely generated subgroups.
C1430 assumes (2) directly for its chosen pair, even when \(H\) is infinitely generated.
C1239 identifies first self-Tor with a conormal bimodule in its localization setting and serves only as motivation.
The resolution, homotopy, projections and denominator argument are verified directly above.
I found no missing mathematical premise or unresolved source issue at these interfaces.
This review uses the recorded source units and does not re-audit the original publications, the other assertions of C1239 or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1430 statement](../../claims/Yin_C_A1430_v1.md#statement) | All degrees, arbitrary colors and homogeneous units, and the finite cycle and detection assertions under (2). |
| [Finding](#finding) | [C1430 argument](../../claims/Yin_C_A1430_v1.md#argument) | Whole proof, including the free resolution, balanced homotopy, fixed-degree faces, two-sided common multiples and finite recovery in ambient homology. |
| [Finding](#finding) | [Lin06 U001](../literature/Lin06/Yin_U001.md#crossed-product-and-ore-conventions) | Homogeneous bases and units over a division ring, and the universal property of right Ore fractions used in the series embedding. |
| [Finding](#finding) | [JZLA20 U001](../literature/JZLA20/Yin_U001.md#hughes-free) | Meaning and quantifiers of the cyclic condition assumed for the chosen pair. |
| [Finding](#finding) | [C1239 first Tor](../../claims/Yin_C_A1239_v1.md#localization-and-first-tor) | Identification of the motivating first self-Tor group only. |
