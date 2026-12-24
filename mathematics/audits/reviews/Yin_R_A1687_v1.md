---
author: Yin
---

# Independent review of the first growth interval and scalar trinomials

## Finding

At 2026-12-24T17:26 UTC I independently checked the full statement and argument of [C1727 v1 through its initial decision](../../claims/Yin_C_A1727_v1.md#decision-initial) for Yin.
I worked in an isolated agent context with no role in developing the proof.
I read the submission first and then the cited mathematical inputs at their points of use, without proposer discussions, defenses or prior findings on this submission.
The proof establishes all the stated conclusions.

### The two growth thresholds

C1725 counts parallel edges separately and uses precisely the word growth and summed trace in C1727.
Its bound gives at most one branch below three, and its one-branch formula applies even at negative divergence.
With no branch the cycle has nonnegative logarithm.
With one branch any repetition before returning would trap a walk away from the branch, and every vertex is reached along some first return.
The common suffix starts at the first meeting, possibly the branch itself.
Counting the two arms and suffix gives \(N=d_1+d_2+c-1\), including a loop arm and the case of two loops on one vertex.
Relative to the branch weight each successor has weight \(\beta^{1-l_i}\), by the outgoing eigenvector equation.
Summing and dividing by \(\beta\) gives the first identity in (3), and \(N-l_i=d_{3-i}-1\) gives the second.

Here \(\beta^N\ge2\), so \(\beta>1\).
If \(d_1+d_2\ge4\), (3) gives \(\beta^N\ge2\beta^{(d_1+d_2-2)/2}\ge2\beta\).
The condition \(\beta^{N-1}<2\) therefore leaves only two unit arms or arms of lengths one and two.
In the first case the heights differ by five since the departures use different letters and the suffix agrees.
In the second they differ by \(\pm2\) modulo five.
Even if a product has height zero, some extreme among the three terms occurs exactly once.
Ordering the height quotient toward that extreme makes the translated largest coset term in C1425 equal to \(1\) or \(-1\).
The scalar comparison gives full rank and logarithm at least zero, which transfer by (1).
At \(\beta^N=2\) we have \(\beta^{N-1}=2/\beta<2\).

### Realization and uniformity

C1719 permits the marking \((u,v)\) of the generated subgroup even for identities or repetitions and supplies fixed words and a torsion-free overgroup.
The change of generators gives \(ab=g\), \(ab^2=h\), the required cube relation and heights \(-3,2\).
The inverse substitutions \(g^{-1}=g^2h^3\) and \(h^{-1}=h^2g^3\) preserve uniformity of the positive representatives.
The two-vertex graph has the incoming and outgoing degrees required by the path construction in C1723.
Distinct ends after removing the shared steps enforce the row and column conditions, and every walk extends into concatenations of \(ba,bba\) in order of action, excluding \(aa\) and \(bbb\).
The disjoint interiors preserve strong connectivity and give precisely one fork and one merge.
For a complete return of product \(Xb\) starting at the first old vertex, moving its initial step to the end gives \(bX=b(Xb)b^{-1}\) at the fork.
This conjugates both marked elements by the same unitary.

Each forward string loses three shared steps to give its fixed arm of length greater than one.
An extra block on the common path adds \(3\cdot2+3\cdot3=15\) steps and as many vertices.
Thus \(D\) is fixed and (3) gives \(2<\beta^N\le2\exp((D-1)\log 2/(N-D+1))=2+O(N^{-1})\) uniformly in the marking.
For each fixed \(2<H<3\) one size therefore works for every pair, with both optional restrictions.
The right cosets give copies of the subgroup action with the same regular spectral measure at the identity.
Since the scalar nullity lies in \([0,1]\), a graph lower bound \(L\) gives a scalar bound \(L-\log N\) at this size.
Conversely a scalar bound \(M\) gives the graph bound \(\min(M,0)\), including cycles.
The finite correction preserves individual finiteness in both directions, and equality of nullities gives both injectivity implications on the one-branch class.

### Sources and limits

The cited project results cover the substantive inputs at the scopes below.
I found no missing source for the remaining elementary deductions.
I checked the interfaces against the cited statements and relevant arguments, without a fresh audit of their entire dependency chains.
This finding concerns the reduction and the stated positive interval only.
The equivalences alone give no unconditional conclusion for arbitrary scalar trinomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1727 statement](../../claims/Yin_C_A1727_v1.md#statement) | Both thresholds, exact kernel correction, uniform realization, optional restrictions and all three equivalences. |
| [Finding](#finding) | [C1727 argument](../../claims/Yin_C_A1727_v1.md#argument) | Complete return calculation, height test, common path construction and transfer in both directions. |
| [Finding](#finding) | [C1725](../../claims/Yin_C_A1725_v1.md#decision-reviewed-branch-cost) | Word growth, outgoing eigenvector, branch bound, cycle case and exact one-branch formula. |
| [Finding](#finding) | [C1425](../../claims/Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Ordered scalar comparison with a unique extreme signed unit. |
| [Finding](#finding) | [C1719](../../claims/Yin_C_A1719_v1.md#decision-reviewed-inverse-cubes) | Uniform two-element marking, embedding, torsion-freeness, heights and inverse cubes. |
| [Finding](#finding) | [C1723](../../claims/Yin_C_A1723_v1.md#decision-reviewed-sparse-rate) | Path substitution only, including endpoint choices, nilpotence, connectivity and variable padding. |
