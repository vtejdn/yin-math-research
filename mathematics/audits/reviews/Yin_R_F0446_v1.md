---
author: Yin
---

# Independent review of marked positions on all corners of a cube

<a id="finding"></a>
## Common exterior event and retained designations

On 2026-12-15T20:35 UTC an isolated Codex reviewer outside proof development checked the full counting argument in Yin_C_F0442_v1.
The reviewer formed the initial finding from the candidate, the two-site statement and the Task scope, without prior review conclusions, development dialogue or author defenses, then checked the cited proposal and the source comparison below.
The argument establishes the stated common exterior probability for every fixed choice of the parameters.

For a binomial count of mean \(\mu\), the probability of at least \(t\) successes is at most \((e\mu/t)^t\) for positive integer \(t\), by counting successful \(t\)-subsets.
At the marked-degree cutoff the ratio is \(O(1/\log n)\) even for a row with all positions allowed.
For the unordered edges meeting the low-degree set it is \(O(n^{-1/2})\) at the second cutoff, since there are at most \(n^{3/2}\) such edges.
Rounding the thresholds up, both errors are \(o(n^{-B})\) even after the required union over rows.
Each such unordered edge accounts for at most two outgoing designations.
At least \(\delta b_n n/2\) designations remain, forcing some eligible row with at least \(\delta b_n/2\ge mk\) of them.
Summing the success probabilities over these rows gives at least \(n^{-B}/2\), so one fixed row succeeds with probability at least \(n^{-B-1}/2\).

For marked degree \(d\), the random ordering admits at least one successful prefix among at most \(d^{mk}\) prefixes on this event.
The cost \((\log n)^{2mk}\) is \(o(n)\).
Selecting \(d\) and the ordered tail by averaging leaves a success probability of at least \(n^{-B-2}\).
Equal Bernoulli parameters and the independent random ordering give equal mass to every injective completion of those data.
These data concern only the row and the ordering, so the exterior retains its original product law.
Conditioning on success itself here would invalidate that argument.

For part sizes \(s_p\), the chance that a fixed injection fits a random balanced partition is \(\prod_p(s_p)_k/(N)_{mk}\), with falling factorials.
This positive constant is independent of the injection and the exterior.
For a fixed partition given a fit, the admissible injections form a Cartesian product with the uniform law.
Averaging therefore gives the required partition, and each tuple of unordered groups has exactly \((k!)^m\) orderings with identical success tests.
Each \(s_p\) is at least a fixed positive multiple of \(n^{1/2}\) eventually, so \(\binom{s_p}{k}\ge(s_p/k)^k\ge n^{k/3}\).

With the exterior fixed and \(m>1\), induction applied to the product of the two last-coordinate slices bounds the conditional cube probability below by the \(2^{m-1}\)-st power of their mean product over the other coordinates.
Averaging that mean product over the independent last-coordinate pair gives \(\mathbb E_u(\mathbb E_v f(u,v))^2\), where \(v\) is the last coordinate.
Convexity thus gives the stated \(2^m\) power, including equality for \(m=1\).
Applying convexity to the exterior average uses one common exterior at all corners.
Since \(k/3>(B+2)2^m\), deleting coincident pairs costs at most \(m n^{-k/3}=o(n^{-(B+2)2^m})\).
Some fixed surviving tuple consequently has exterior success probability at least \(\tfrac12 n^{-(B+2)2^m}\), which exceeds the claimed bound eventually.

Distinct equal-size choices leave nonempty differences on both sides even when they overlap.
For fixed edge weights the increment adds the weights on \(J_p^1\) and subtracts those on \(J_p^0\), with common positions canceling.
The union has size at most \(2k\) and is disjoint from the other axes.
For \(m\ge1000\) and \(r=2k\) this supplies the support and corner membership required by the two-site test whenever designations imply membership in its \(G(x)\).
The analytic hypotheses of that test, the availability of sufficiently many such designations and the F0012 convergence questions remain outside this finding.

### Source scope

The counting proof derives the box bound directly by repeated Jensen inequalities.
For attribution, the reviewer checked Green and Tao, [Linear equations in primes](https://annals.math.princeton.edu/2010/171-3/p08), *Annals of Mathematics* 171 (2010), pp. 1811–1812, Definition B.1 and Lemma B.2, equations (B.1) and (B.5).
On the finite nonempty subset spaces, putting \(f\) at the zero corner and \(1\) elsewhere gives \(\mathbb E f\le\|f\|_{\Box}\), whose \(2^m\)-th power is the displayed bound because \(f\) is real and nonnegative.
This comparison checks the statement and normalization only.
The local proof requires no external box inequality.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Marked cube](../../claims/Yin_C_F0442_v1.md#statement) | All fixed parameters, adaptive designations, changed positions and common exterior probability. |
| [Finding](#finding) | [Sampling proof](../../claims/Yin_C_F0442_v1.md#proof) | Degree tails, row selection, conditioning on the ordered tail, partition and uniform subset laws. |
| [Finding](#finding) | [Cube selection](../../claims/Yin_C_F0442_v1.md#box) | Full induction, common exterior average, collision loss and deterministic selection. |
| [Finding](#finding) | [Two-site test](../../claims/Yin_C_F0440_v1.md#statement) | Support sizes, signs and designated halves at the relevant corners only. |
| [Finding](#finding) | [Central row proposal](../../ledger/Yin_L_F0080_v8.md#cube) | Scope of the central counting step and freezing before exterior sampling. |
| [Finding](#finding) | [F0012 Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Context for the intermediate result only. |
