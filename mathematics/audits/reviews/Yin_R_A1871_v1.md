---
author: Yin
---

# Independent review of the determinant bound for lifts of the two marker computations

## Finding

At 2026-12-26T04:46 UTC I found the full statement and argument of [C1906 v2, initial decision of 2026-12-26T04:43 UTC](../../claims/Yin_C_A1906_v2.md#decision-initial) correct, including (8) for every permitted choice of preimages and tests.
I was the isolated reviewing agent for Yin and took no part in developing the proof or its revision.
I first checked the statement, argument, relevant [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) and mathematical inputs.
After forming my initial judgment I saw the revision description in the fixed file and checked the selected decisions and review coverage of the dependencies.
I used no development discussions, earlier version or prior review of C1906.

### Reference implementation

For the involution model in C1114, the first two free factors give \(b^{-1}aba=baba\ne1\).
In the first list construction one may include the input group, address group and free list generators in \(H_b\) before adjoining the stable letters.
The subgroup \(H_b\times\langle z\rangle\) survives both constructions by the [HNN normal form used in C491](../../claims/Yin_C_A0377_v3.md#normal-form-source).
Indeed each list of conjugates projects to free generators, since successive distinct binary words leave a nonempty intervening free word.
The corresponding lists multiplied by the data project to the same generators and commute with the designated fixed subgroup.
Thus the indicated identifications are isomorphisms of the associated subgroups.

In C491 (4) the last marker is reached after \(b-1\) shifts and \(V^{1-b}\) removes exactly these shifts.
The first application therefore gives the row product in \(W_0^*W_0\) on the first corner.
The second gives the distinct time words with the common factor \(\sigma^{b_1}\), which cancels in the conjugation of \(x'\).
Hence \(D_l,D_l^*\) read the specified labels and their inverses there.
The time indicators act on the left, while the initial Boolean list calculation uses subtraction and division by two.
The register update \(h_z u+(F_j-1)v\) contains only one explicit \(h_z\) per product.
Passing between times keeps the instruction formulas fixed, including the slots reading rotations and stable letters.
The top row uses \(S^{-T}S=S^{1-T}\) in the reference group, and the change to \(1-P\) and the four possible tests agree with C1114 (3)–(4).
None of these corner identities is required of the lifted letters.

### Logarithms and elimination

I checked C513 (2) with the summed matrix trace.
The [HS07 source record](../literature/HS07/Yin_U001.md#affiliated-logarithms) gives multiplicativity, closure under the ring operations and the reciprocal singular law for an inverse, so finite full logarithm characterizes units.
Conjugating a shear to its inverse then gives logarithm zero.
For coefficients \(L_j\) in the logarithmic ring, \(C=(I+\sum_j L_jL_j^*)^{-1/2}\) has inverse in that ring and \(CL_j\) is bounded.
The [regularized submean calculation](../../claims/Yin_C_A0509_v1.md#the-leading-coefficient-and-its-cost) applies to this bounded polynomial by the [positive mixed derivative](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison).
Height characters preserve the boundary laws, so decreasing the regularization to zero and cancelling \(\ell(C)\) gives the asserted bound with no condition on ranks.

The two summands in \(2B\) have distinct images by (1), also after inversion of the reference words.
The quotient of the actual words thus has infinite order, giving \(\ell(B)=-\log 2\) by the circle integral.
The same integral gives \(\ell(p_{00})=-\log 2\) and \(\ell(z-1)=0\), including the signed versions.
For \(2Q_0=u+v\) the images differ even if the two outer lifts are unrelated.
If either word is trivial, \(1-Q_0\) is half a difference of distinct words.
Otherwise \(1-\operatorname{Re}u=|1-u|^2/2\) and its counterpart for \(v\) both have logarithm \(-\log 2\).
The traced logarithm on the regularized segment has nonpositive second derivative as in (9).
Removing the positive real part by congruence leaves \(1+iH'\) of modulus at least one.
Norm upper semicontinuity of the full logarithm passes the lower bound to the limit in the required direction.

In the construction of C347 the product equation adds an identity on the intermediate variable, while inversion puts the old full matrix into the auxiliary block up to row and column permutations and signs.
Schur elimination thus gives (10) with one contribution per inverse occurrence.
For (11) one applies C513 to the polynomial systems before any elimination.
At each inverse node the constant full matrix of its argument is a unit by the constant hypotheses.
Starting with the innermost nodes, invertibility of each actual full matrix and its auxiliary block gives the actual inverse by elimination.
This avoids taking a constant coefficient of an affiliated inverse.

### Specializations and the bound

For every occurrence of \(p_1\), including an adjoint copy, the first inverse has negative \(\rho\)-degree in its subtracted term and the second has positive degree.
Since \(D=(1-T_-)t\), replacing the first inverse by \(tD^{-1}\) preserves its value and changes the pivot logarithm by zero.
The constant \(-T_-t\) costs at most \(2\log 2\) from \(1-Q_0\) in its signed form and \(p_{00}\).
The intervening product has total degree zero, even when the long powers fail to cancel.
The explicit \(t\) consequently kills \(p_1\) at zero.
The inverse argument \(U_1[0]=1-V_1 C_1\) remains, as does \(J_1[0]=1-V_1\) when the corresponding test is present.
On the \(\rho\)-kernel the \(V_1\)-height gives constant one in each, since every letter in \(C_1\) has zero \(V_1\)-height.
The opposite height works for the independently lifted reversed products.
The two signs of the \(V_0\)-height likewise treat \(J_0\) and its adjoint.
All these heights are onto by the indicated lifts.
This verifies (13), including inverse nodes in expressions whose outputs vanish.
Both occurrences paired by the final Gram product now have zero in place of each second marker, and the remaining degree-zero data retain their actual adjoint relation.

After \(W_1\) vanishes, every read label vanishes and each selector is \((1-\widetilde z)^{-1}=-(1-w)^{-1}w\) for \(w=\widetilde z^{-1}\).
Only the preimage of the stated product subgroup is needed for the square block.
There \(w\) has height one for the homomorphism \(-\deg_z\).
Each surviving product in an instruction contains at most one factor \(z'\) of height minus one, and
\[
 wXz'Y'=(wXw^{-1})(wz')Y'
\]
lies in the logarithmic ring of the height kernel, also at \(S\)-height zero.
The remaining inverse arguments \(1-w\) have logarithm zero both before and after specialization.
The start and last selectors vanish, leaving (14), whose constant coefficient in the \(S\)-height is the identity even for entrywise choices.
Thus (11) gives \(\ell(B_*)\ge0\).

On the spectral space of the specialized stack for \([0,s]\), the first output has norm at most \(s\) times the input norm.
The space lies in the domain of that first block because projecting the closed stack onto the first output gives a restriction of the block.
Projection onto the \([0,s]\) space of \(|B_*|\) is injective there, by the strict inequality on the complementary space.
Polar decomposition gives the trace comparison, and integrating bounded increasing truncations of the logarithm gives \(\ell(F[0])\ge2\ell(B_*)\) since the positive parts are integrable.
This includes the empty test set and supplies the output unit needed in (11).
Every counted address inverse and both first power inverses per \(p_1\) use distinct scalar equations.
Hence \(N_B+2N_1\le M\), and scaling adds \(M\log q\) to the lower bound while coefficient collection can only decrease the absolute sum.
Finite full logarithm implies injectivity, so the omitted-zero convention gives the same answer.

Since \(\|Y\|\le qC_*\), the integral of the negative part of the logarithm satisfies
\[
 t\,\operatorname{Tr}\mathbf 1_{(0,e^{-t}]}(|Y|)
 \le \operatorname{Tr}\log^-|Y|
 \le M\log^+(qC_*)-\ell(Y).
\]
At \(t=cP_j\), C1114 (6) would force growth at least proportional to \(P_j^{9\cdot10^{-10}}/(1+\log P_j)^{C_1}\).
This excludes that tail for these lifts of the fixed formulas.
The argument leaves arbitrary changes after linearization and the unrestricted torsion-free questions outside its scope.

### Source scope

The selected decisions for C513, C491 and C1114 have applicable coverage in [R456](Yin_R_A0456_v1.md#review-bindings), [R433](Yin_R_A0433_v1.md#review-bindings) and [R1068](Yin_R_A1068_v1.md#review-bindings), respectively.
I found no missing source for the uses above.
I relied on the recorded external source checks and the established C1114 tail for comparison, without a new audit of the original external proofs or the construction of the small input spaces.
Only the algebraic equations of C347 enter, independently of its Brown measure hypotheses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1906_v2.md#decision-initial) | Fixed proposal dated 2026-12-26T04:43 UTC with its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1906_v2.md#statement) | All reference and lift hypotheses, independent occurrences, allowed instructions, test subsets, (8), uniformity and tail comparison. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1906_v2.md#argument) | Whole proof including (9)–(14), actual inverses, reversed negative pivot, signed heights, specialized Gram matrix, spectral comparison and scaling. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic ring, full determinant, units, shears and (2) for cyclic extensions with affiliated coefficients. |
| [Finding](#finding) | [C347](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Construction of the auxiliary and full systems for actual rational expressions. |
| [Finding](#finding) | [C491](../../claims/Yin_C_A0491_v1.md#decision-reviewed-torsion-free-circuit) | Reference address, instruction order, routing, two power computations, list reading and time blocks. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Involution model, embedded data, modified square block, four tests, Gram template and pre-interval estimate (6). |
