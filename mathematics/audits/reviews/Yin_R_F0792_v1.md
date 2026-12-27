---
author: Yin
---

# Independent review of the finite correction on the silent input

## Finding

At 2026-12-27T16:59 UTC I found the [statement](../../claims/Yin_C_F0788_v1.md#statement) proved at its stated scope, including both choices of the last phase.
I reviewed the entire argument of the [16:55 candidate](../../claims/Yin_C_F0788_v1.md#decision-silent-equation-candidate) as an isolated agent for Yin with no role in its development.
I received the fixed candidate, the permitted inputs and the points to test.
I checked the dependencies at the uses below without consulting development discussions or earlier reviews.
I found no mathematical gap or missing source at these interfaces.
This finding takes the cited results as inputs and does not provide a new full-chain audit of their proofs or of Axis B.

### The two corners and the local substitution

In the reversed minus flag, both \(C=I-e^-\) and \(D_s=I-\Phi(e)^-\) have identity diagonal exactly on the silent layers.
The unshifted invertible substitution restricts there to the drift tensored with identity.
If \(K\) is the sandwiched equal-index inverse block in the proof, then \(C-KB_0C\) and \(D_s-D_sB_0K\) are strictly triangular in their respective corners.
The finite inverse sums therefore give the same two-sided inverse \(F_s\) between the two ranges.
The individual normalized input and output actions preserve the [full terminal space](../../claims/Yin_C_F0688_v1.md#algebra), so this construction stays in that space even with oblique idempotents.
It uses no stable noise ideal on the silent layers.
Every \(F_s B_j C\) for \(j>0\) has zero diagonal, by \(C\) on noisy layers and \(B_j\) on silent ones.
The zero corner permits \(F_s=0\).

The finite determinant supports admit distinct integer weights on monomials.
After the permitted exclusions, the least-weight coefficient is bounded away from zero on each compact region.
All the higher weights give a uniformly smaller sum for sufficiently small fixed \(\epsilon\), even under independent unit factors.
The small shifts preserve invertibility.
For the actual \(U_j(i)=U_j-c_j(i)I\) the first drift shift cancels and the second leaves \(\sum_j(\sigma_j-1)c_j(i)B_j\) in the substitution.
Thus the first inverse is constant in \(i\), while \(d_iF_i\) is an adjugate polynomial on both sides.
At each site the old inverse times the change of substitution is a sum of normalized noise terms with auxiliary coefficients.
Inverting identity plus this sum by the characteristic polynomial converts inverse blocks in either direction with bounded coefficients.

In (4) insert \(e=\sum_j T_jN_j\) on the left of \(C_\rho\).
The inserted noise survives conversion of the terminal blocks.
Using \(e^2=e\) retains the left projection when splitting before the final noise and inverse block.
Polynomial generation expands the preceding terminal on the fixed list without inverting a possibly degenerating word basis.
At equal sites \(N_{k,oo}=N_k\) and \(|b_o d_o|\) is bounded below, which gives the required coefficients.
The finite formulas at \(o\) and the bounded word lengths give a common clearing of bounded degree for these choices.

### Checking the physical equation

The scalar matrices satisfy \(V_j+\operatorname{diag}c_j=W_j^\circ+\operatorname{diag}w_j\) and \(Z'_j+\sigma_j\operatorname{diag}c_j=\sigma_j((W_j^\circ)^{\mathsf T}+\operatorname{diag}w_j)\).
There is no conjugation of the fitted diagonal.
Consequently \(\Delta_j H_j=\sigma_j(W_j^\circ)^{\mathsf T}H_j-H_jW_j^\circ-(\sigma_j-1)H_j C_j\), with the reassigned sites handled by their additional forces.
For the initial \(f\), subtracting (5) from (6) leaves precisely \(f_i\mathcal L_j(i,p)\bar h_j(p)\).
On the retained square its range lies in \(\operatorname{diag}(f)\operatorname{ran}(\mathcal L_j)\), with both factors restricted to that square.
Only finitely many such multiples occur, so the fixed rank losses can be prescribed sufficiently small on the successful events.

At fixed input \(i\), (4) recovers the first component in (8) exactly.
The second component differs by the center at \(o\) minus the site ratio times the initial value there, giving \(+\xi y'_i(D^{\rm pr}_{\lambda,i})\) in (8).
Expanding \(F_{i,ab}N_0(i)\) therefore subtracts that correction with \(\delta_{ab}\).
In the negative auxiliary sum, writing the term with label \(\beta'=(\lambda,a,c)\) using (7) leaves the additional multiplier
\[
 \left[m_{i,j}(T^-_{\beta',\cdot})(i)-(T^0_{\beta',i})^-\right]B_j(U_j(i))_{cb}.
\]
Both evaluations use the same direct lists at input \(i\).
The remaining shifted drift on the increment is \(R_{\beta,i}\sum_j\sigma_j c_j(i)B_j\).
These three signs give exactly \(H_{\beta,i}\).

For each formal scalar term the entire previous channel factor \(M\) is carried through the chosen linear operations.
After \(u\ge1\) increments the corresponding product has the form
\[
 M B_{j_1} (F_s B_{j_2} C)\cdots(F_s B_{j_u} C)F_s,
\]
since \(CF_s=F_s\), with an empty middle product at \(u=1\).
This also holds for a change of label in (8).
The rightmost factor kills the noisy diagonal blocks and \(u=d_0+1\) forces the product to vanish.
The proof retains the contributions to \(H,\Theta,G\) at the step where right multiplication by \(F_s\) makes the next increment zero.
The extensions agree on earlier centers and the diagonals are summed with their original tags, so the finite sum solves (9) without requiring a single optimizing diagonal map on all steps.

Now \(F_sB_0C=C\) gives \((RB_0+H)C=-\Theta C\).
Splitting \(G\) on \(C+E\) yields precisely the subtraction on \(C\) in (11).
The \(V_j(i,i)\) term remains, the omitted columns use (10) with the actual coefficients, and the initial fitting error remains on the full input.
Left multiplication of the second equation by \(MF_s\) and splitting the unshifted drift on \(C+E\) gives (12), with the full signed reassigned letters in its last sum.
A common prefix merely changes the measuring rows.
The same two rows therefore work in both local terms.

### Numerical choices and the two limits

The initial receiving profiles are fixed monomials in the shifts and phases, multiplied by \(b\).
They include the needed phase products, so the fitted angular bound applies even at zero cutoff.
For each fixed column and projected letter, (13) bounds \(f\) outside at most \(2\zeta n\) sites up to a factor \(\sqrt 2\).
The extension threshold can be fixed from the list sizes before reducing \(\zeta\).
Hence the projections give uniformly bounded interpolation coefficients in the column variable.
For the prescribed site ratio the receiving profile keeps its previous weighted bound and the column factor has modulus one.

A term \(D=\operatorname{diag}(f)Y\operatorname{diag}(g)\) satisfies
\[
 \mathbb E\|X_{\rm prev}^{1/2}D e_p\|^2
 \le C_{\rm prev}^2\|\sqrt{T_{\rm prev}} f\|_\infty^2
           |g_p|^2\,\mathbb E\|Y e_p\|^2
\]
by (103), also when \(X_{\rm prev}\) depends on \(Y\).
The full differences have the second moment bound from the entries.
Each bounded fitted matrix has a deterministic part of bounded norm and a passing-pair part with entries \(O(1/n)\).
Failed pairs contribute to the remainder.
Changing a smaller-endpoint record therefore affects only one row and column of each raw array.
This verifies the rank and column assumptions at every step.
The new diagonal estimate in (103), the decreasing weights and the local terms of (9) propagate (13).

In a preceding crossing a projected center at \(o\) uses fixed interpolation values there times bounded functions of the input.
The site-ratio center instead uses the common factor \(h_j(o)f_o\) times \(\bar h_j(i)\).
These evaluations, the anchor matrices and the coefficients of (4) can all be left unevaluated during the numerical choices.
Expanding the local polynomials beforehand keeps the scalar lists independent of level and of the choice of \(o\).
No root or measurement parameter enters the scalar optimization.
The numerical trace losses exclude at most \(4/3\) times their sum in fractional size when requiring \(a_o,b_o\ge1/2\).
This leaves an anchor in \(D\) with bounded evaluations at every earlier step.
With projections throughout, (4) and (7)–(9) need only \(b_o\ge1/2\) there, since no unweighted later increment at \(o\) enters these evaluations.
This freedom does not extend the permitted roots of any separate probabilistic observation test.

The last diagonal list satisfies the previous weighted bound and undergoes no subtraction.
Thus the old size \(v\) precedes this last step, while \(v_{\rm d}\) measures the final weighted direct profiles.
The bounds apply to the tagged scalar list with the stipulated deterministic spaces and positive thresholds.
In particular they supply no separate lower bound after an arbitrary channel cancellation.

At fixed size and finite support the rescaled raw entries stay bounded by (13) and decreasing weights.
First take the common ridge limit, then the subsequence of joint finite approximations of the entries and pair functions.
The deterministic fit and direction data remain fixed.
Entrywise convergence follows from the separated factors, including the bounded weight ratios and unweighted projection coefficients.
Only the actual law needs the rank statement for the remainder.
The general-law estimate supplies a witness on the prescribed events, with sizes from the limiting forms.
It requires no convergence of the sample contractions themselves.

The row-weighted identities pass coefficientwise with arbitrary fixed input columns and their corresponding forces.
In particular \(a_i=0\) permits a nonzero limit of a weighted increment.
The projected direct lists converge unweighted, and the spread count passes by closedness for nonzero limiting projected size, using one common projection for each fixed input and letter.
The site-ratio list uses the weighted limit and its diagonal bound.
Neither a division at a zero weight nor convergence of inverse solutions is used.
The recovery of coefficients from observations, exterior estimates and admissible sparse changes remain outside the conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Column coefficients](../../claims/Yin_C_F0788_v1.md#statement) | Entire claim for arbitrary strict layers and upper laws with the two specified choices of centers. |
| [Finding](#finding) | [Silent inverse](../../claims/Yin_C_F0788_v1.md#argument) | Both oblique corners, terminal membership and (3). |
| [Finding](#finding) | [Local substitution](../../claims/Yin_C_F0788_v1.md#substitution) | Unit factors, shifts, constant plus component, terminal expansion (4) and clearing. |
| [Finding](#finding) | [Predictions](../../claims/Yin_C_F0788_v1.md#profiles) | Initial fit, later residuals, tagged coefficients and (7). |
| [Finding](#finding) | [Recursion](../../claims/Yin_C_F0788_v1.md#recursion) | Preceding crossing, local terms, diagonal choices and finite termination of (8)–(9). |
| [Finding](#finding) | [Physical equation](../../claims/Yin_C_F0788_v1.md#equation) | Full identities (10)–(12), including omitted columns and drift signs. |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_F0788_v1.md#limit) | Induction (13), rank changes, separation and final direct list. |
| [Finding](#finding) | [General laws](../../claims/Yin_C_F0788_v1.md#weights) | Order of limits, anchor, zero weights, witness and spread. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular rational sample context only. |
| [Finding](#finding) | [Physical comparison](../../claims/Yin_C_F0772_v1.md#statement) | Paired coordinates, root conventions, regular sites and direction laws. |
| [Finding](#finding) | [Rank allowances](../../claims/Yin_C_F0772_v1.md#allowance) | Fixed small losses in the fitted decomposition. |
| [Finding](#finding) | [Shifted drift](../../claims/Yin_C_F0762_v1.md#transfer) | Signed transpose, reassignment and fitted diagonal. |
| [Finding](#finding) | [Strict upper fit](../../claims/Yin_C_F0762_v1.md#fit) | Application to arbitrary complex upper entries. |
| [Finding](#finding) | [Coefficient matrices](../../claims/Yin_C_F0756_v1.md#coordinates) | Deterministic parts, pairwise discrepancies and range of errors. |
| [Finding](#finding) | [Angular predictions](../../claims/Yin_C_F0780_v1.md#statement) | Successive extension, interpolation, common projection and spread. |
| [Finding](#finding) | [Fitted phases](../../claims/Yin_C_F0780_v1.md#fit) | Initial center error at every cutoff. |
| [Finding](#finding) | [Noisy reference](../../claims/Yin_C_F0767_v1.md#statement) | Individual components and diagonal supports of the idempotents. |
| [Finding](#finding) | [Terminal identity](../../claims/Yin_C_F0767_v1.md#noisy) | Left projection and insertion of a final noise. |
| [Finding](#finding) | [Paired substitution](../../claims/Yin_C_F0653_v1.md#flip) | Common auxiliary order, inverse conversion and transpose. |
| [Finding](#finding) | [Polynomial lists](../../claims/Yin_C_F0695_v1.md#lists) | Bounded local word expansions. |
| [Finding](#finding) | [Individual spaces](../../claims/Yin_C_F0688_v1.md#algebra) | Definition of the full terminal space for the minus orientation. |
| [Finding](#finding) | [Successive bound](../../claims/Yin_C_F0778_v1.md#statement) | Record assumptions, weighted inputs, column bounds and finite-support limits. |
| [Finding](#finding) | [Successive choice](../../claims/Yin_C_F0778_v1.md#successive-choice) | Numerical diagonals in (106) and bounds (103). |
| [Finding](#finding) | [Two sizes](../../claims/Yin_C_F0782_v1.md#statement) | Scalar upper and lower bounds with the stated event and threshold qualifications. |
| [Finding](#finding) | [Final step](../../claims/Yin_C_F0782_v1.md#step) | Direct diagonal terms and preservation of old corrections. |
| [Finding](#finding) | [Finite approximations](../../claims/Yin_C_F0782_v1.md#laws) | Joint pair functions, limiting forms and common witness. |
