---
author: Yin
---

# Joint visibility for forcing outside the reserved rows

<a id="finding"></a>
## Independent finding

At 2026-12-15T20:27 UTC I independently checked the full [F0439 v1 candidate of 2026-12-15T20:25 UTC](../../claims/Yin_C_F0439_v1.md#decision-forcing-candidate) as an isolated Codex reviewer for Yin.
I took no part in developing the argument and received no development dialogue or author defense.
I formed my findings from the candidate, its mathematical inputs and the Task scope before comparing earlier reviews of the inputs and checking the two intended applications.

The statement, both basis bounds and the central response conclusions hold under the stated tests.
The exponentially small failure bound concerns a simultaneous implication for fixed parameters.
It gives no estimate for failure of the norm test or for probabilities conditional on passing the tests.

### Choosing the sets and controlling the forcing

In the first range of F0416 (6), the row comparison costs \(\exp(-c\sigma n)\) per pattern against a support and pattern count of \(\exp(O_g(\theta\log(1/\theta))n)\).
For fixed \(\sigma\) the leakage estimate has exponentially small failure probability, and the Gaussian combination of violations is a deterministic existence argument.
The individual diagonal cutoffs and the combined cutoff have expected union size \(o(n)\) by (D-trunc), since the latter requires an active diagonal of modulus larger than \(1/\sum_\beta |c_\beta|\).
Independence of the site indicators gives an exponentially small tail at \(m/2\).
Thus the choice in F0432 applies at these fixed fractions, for all color inputs at once.
Its admissibility tests involve only the diagonals and edges meeting \(A\).

The projection \(Q\) is Borel in \(X_{O,T}\), for instance by ordered orthogonalization of its columns, skipping zero residuals.
The squared norms of \(Qe_i\) sum to \(\operatorname{rank} Q\le |T|\).
For any allowed \(J\), the columns \(Qe_i\) with \(i\in J\) together have Hilbert–Schmidt norm at most \(1/2\).
Since \(f=Mv\) is supported on \(J\subset O\), \(\|(1-Q)f_O\|\ge\|f\|/2\).
The \(T\)-columns contribute zero after projection, and the remaining operator has norm at most \(n^2+1+R\).
This also works when \(T\) is empty and requires no inverse on \(T\).
For the transpose use the projection from \((X^{\mathsf T})_{O,T}\) and take the union of the two excluded sets.
Both projections use only extra edges meeting \(T\), so neither choice reads an edge inside \(V_0\).
The event on which the conclusions hold may use those edges.

### Exterior recurrence and residuals

Choose the top \(l\) sites in \(O\) with any tie breaking.
For inputs \(c_\beta v\) the squared exterior input is \(F_l\), and the squared output on the tested reserved rows is at most \((1+R)^2 F_l\) since those rows miss \(J\).
Conjugating the transpose equation gives the same calculation for \(M^*\) with coefficients \(\bar c_\beta\) and vector \(\bar v\).
Thus (3) follows directly from the exterior inequality without the principal block test of F0432.
The full product of \(1+C_1/l\) is at most \(e^{C_1}n^{C_1}\), and its last half is bounded by a constant.
At \(l=m\), \(m b_m^2\le C_1t(v)^2\), giving the cap since \(\theta\) is fixed.
If \(t(v)=0\) then \(v_O=0\) and \(f=0\), with no assertion about \(v_T\).

For the extension of F0428 let \(E_0\) be its input exceptional set and write \(B\) for the full pencil there.
After enlargement to \(E\), the principal rows and deleted small-coordinate rows both lie in \(E_0^c\).
Hence \(\|(Bv)_{E_0^c}\|\le c\) bounds the residual contribution in its (3) and leaves at most \(\tau n\) deleted rows above \(c/\sqrt{\tau n}\) in residual norm.
The singular count and rectangle estimates make no residual test, and the union over fixed labels still allows data-dependent \(E_0\).
This checks the extension for the full tuple hypotheses there.

Here the compact scalar families for the two orientations have nonzero noise.
Take the exceptional allowance at \(\kappa/2\) before fixing \(\theta\) small enough for \(3m+r\) and the stated count budget.
When \(t(v)>0\), excluding \(J\) after trimming costs at most \(rC_2^2/n\) in squared norm after division by \(t(v)\).
The remaining squared norm is at least \(1/4\) eventually, of which at most \(1/16\) lies below \(1/(4\sqrt n)\).
The cap therefore gives at least \(3n/(16C_2^2)\) sites at or above that threshold.
This fixed fraction may depend on \(\theta\), and the residual vanishes off the exceptions.
The extended estimate is simultaneous over all such vectors and shifts.
More than \(\kappa n\) moduli at most \(s\) force \(ct(v)\le\sqrt n\,s\), yielding both stated norm bounds.

### Two columns and central responses

The function \(t(Pu)\) is a finite minimum of continuous homogeneous lengths.
Its unit sublevel contains the ball of radius \(1/K\) and is contained in the ball of radius \(n^{L+C_0}\), enlarged by \(K\) in the weaker case.
Radial contraction and rational approximation give the same positive determinant supremum over strictly feasible rational complex pairs, so a first pair above half that supremum is Borel.
Replacing one column by \(u/t(Pu)\) for \(u\ne0\) gives the factor two by determinant multilinearity.
In particular \(\|U_0^{-1}\|\le2\sqrt2 K\), and \(\|U_0\|\) is at most \(\sqrt2\) times the outer radius.
For unit \(w\), replacement gives \(t(PU_0w)\ge 1/(2\sqrt2)\), while deleting both half lists costs at most \(m\) sites and leaves squared Hilbert–Schmidt norm at most \(2C_2\).
Scaling by \(\sqrt n\) gives the directional lower threshold \(c/(2\sqrt2)\), and the two full lists leave row norms at most \(\sqrt2 C_2\) outside at most \(2m\) sites.
The polynomial row bound follows from (1) on the two feasible columns independently of \(K\).

For the responses, the union of the supports with \(j\) is allowed.
The \(j\)-coordinate of \(v\) equals \(\mu\), and disjointness gives \(\|(Mv)_{j^c}\|\ge n^{-C_0}\|\xi\|\).
Thus for unit coefficients \(\|v_O\|\ge\max(|\mu|,n^{-C_0-3}\|\xi\|)\ge n^{-C_0-3}/\sqrt2\), including the case of no extra columns.
Using (1) again gives the claimed coordinate threshold for large \(n\).
This applies at each invertible \(Y\) under the same tests, with no bound on \(H\).
It supplies visibility for the indicated disjoint sources only.
The hypotheses on the central cube and the proposed marked-pair comparisons remain separate from this result, as does completion of F0012.

### Sources

I found no missing substantive source for the new deductions.
I used the unchanged reserved-row and leakage estimates and the two preliminary estimates of F0428 at the scopes checked in [the normalization review](Yin_R_F0436_v1.md#finding) and [the spread review](Yin_R_F0432_v1.md#finding).
I checked the recorded [BCH24 row estimate](../literature/BCH24/Yin_U001.md#bch24-u001) at this interface and relied on the existing source checks for the unchanged inputs without auditing the original articles anew.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Forced visibility](../../claims/Yin_C_F0439_v1.md#statement) | All hypotheses, selection, probability, simultaneous estimates and transpose. |
| [Finding](#finding) | [Projection and recurrence](../../claims/Yin_C_F0439_v1.md#proof) | Complete argument through the central response conclusion, including (3). |
| [Finding](#finding) | [Common basis](../../claims/Yin_C_F0439_v1.md#basis) | Both lower singular hypotheses, dependence on K and Borel choices. |
| [Finding](#finding) | [Central site](../../claims/Yin_C_F0439_v1.md#response) | Support, singular and coordinate bounds for every allowed collection. |
| [Finding](#finding) | [Trimming and normalization](../../claims/Yin_C_F0439_v1.md#spread) | Full residual extension, constants, basis and central combinations. |
| [Finding](#finding) | [Scalar model](../../claims/Yin_C_F0432_v1.md#statement) | Coefficients, scales, shift and norm test. |
| [Finding](#finding) | [Central row changes](../../claims/Yin_C_F0437_v1.md#statement) | Intended interpretation of the response columns only. |
| [Finding](#finding) | [Marked pairs](../../ledger/Yin_L_F0080_v8.md#minor) | Motivation for disjoint sources only. |
| [Finding](#finding) | [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar linear case of Axis A only. |
| [Finding](#finding) | [Reserved rows](../../claims/Yin_C_F0432_v1.md#proof) | First exterior range, exponential failure and recursion on the reserved rows. |
| [Finding](#finding) | [Positive fractions](../../claims/Yin_C_F0428_v1.md#statement) | Tuple hypotheses, exceptional allowance, threshold order and simultaneous implication. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_F0428_v1.md#proof) | Both residual uses outside the input exceptions and the union over labels. |
| [Finding](#finding) | [Column replacement](../../claims/Yin_C_F0432_v1.md#basis) | Measurable determinant choice, homogeneity and half lists. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence within each size, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [Exterior inequality](../../claims/Yin_C_F0416_v1.md#choice) | Fixed fractions in (6), tested rows and measurable enlargement. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Exponential leakage estimate and Gaussian combination. |
| [Finding](#finding) | [Good rows](../../claims/Yin_C_F0398_v1.md#proof) | Concentration (6) for a fixed positive fraction. |
| [Finding](#finding) | [Principal count](../../claims/Yin_C_F0428_v1.md#minor) | Unchanged uniform event independent of any residual hypothesis. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0428_v1.md#rows) | Unchanged conditional event for fixed labels and arbitrary exceptional values. |
| [Finding](#finding) | [BCH24](../literature/BCH24/Yin_U001.md#bch24-u001) | Recorded linear concentration and symmetrization scope. |
