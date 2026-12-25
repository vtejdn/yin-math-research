---
author: Yin
---

# Independent review of the integral coefficient test at a common power

## Finding

At 2026-12-25T05:29 UTC an isolated agent for Yin found no gap in the full statement and argument of [C1874 v1](../../claims/Yin_C_A1874_v1.md#decision-initial) on the stated inputs.
The reviewer had no role in developing the proof and received the proposal through its initial decision, its mathematical prerequisites and applicable rules, without development dialogue, defenses or prior findings on the submission.
The signed permutation result was checked as supplied through [C1873 v1's initial decision](../../claims/Yin_C_A1873_v1.md#decision-initial), which was open.
Acceptance of the conclusions using that result requires resolved support for the same statement.

Commutation with the unitary \(Z\) implies commutation with its spectral projections, hence with any Borel root \(R\).
In particular \(P_{p-j}R^{j-p}=(P_jR^{-j})^*\).
The weights \(\widehat P(\omega)/p\) sum to \(I\) by finite Fourier inversion.
Their positivity gives \(\operatorname{Re}(\widehat P(w)/(1-w^p))\ge I/2\) by the scalar resolvents in C1870, so the inverse and the contraction exist on the open disk without a grading assumption.
On each smaller circle norm convergence permits termwise integration of both operator squares.
Commutation cancels the root factors, and monotone convergence on each coordinate vector over the group identity bounds the sum of squared integral coefficients in each whole row and column by one.
The coefficient of degree \(p\) in \((I-\mathcal S)^{-1}=P(I-Zw^p)^{-1}\) is \(Z\).
If a column had no term through degree \(p\), every positive power of \(\mathcal S\) would vanish there through that degree.
This forces one signed label per column, exhausts the rows and excludes later terms.

Conversely the distinct degree matrices have orthogonal ranges and disjoint initial projections.
After substitution of the root the squared norm is at most \(|w|^2\).
For \(B=I-\widehat S(w)\) the identity \(B^*(2\operatorname{Re} B^{-1}-I)B=I-\widehat S(w)^*\widehat S(w)\) gives the needed inequality.
Multiplication by \(1-s^p\) on the radius \(s\omega\) leaves a norm limit of the real parts equal to the selfadjoint \(\widehat P(\omega)\).
Thus the finite test suffices for every Borel root, including \(p=1\) where \(S(w)=Zw\).

The strictly positive step degrees give one hitting length \(r_i\le p\) per column and identify its signed product with the corresponding column of \(Z\).
Shifting the initial column by \(\sigma\) changes the sum at that length by \(d_{\pi i}-d_i=0\) because \(ZS=SZ\).
Hence the length is constant along each cycle, and precisely the shorter paths give \(P(1)\) there.
A finite basis orbit of \(Z\) would contribute an atom to its Haar law by the cycle calculation of C1873.
The cycle power identity therefore rules out finite basis orbits of \(U\), and likewise of \(V\).

In the affiliated algebra the identity at one gives \(P(1)=(I-Z)(I-U)^{-1}\), since \(U\) commutes with \(Z\) and its Haar law excludes a kernel of \(I-U\).
Subtracting the second identity gives exactly the ordered product in C1873 with relative permutation \(VU^*\).
Its commuting factor, trace and kernel conventions agree, including the empty positive return family and \(U=V\).
Integrating \(\min(1,4e^{-t/2})\) over \(t\ge0\) with a split at \(t=2\log 4\) bounds the negative logarithmic part in the summed trace by \(k(2\log 4+2)\).
The division closure conclusion uses no torsion restriction, while the positive return count and nonnegative Gram logarithm use torsion-freeness.

For the original evaluations the coefficients \(C_j A^j\) have the required symmetry since \(Z(C_j A^j)^*=C_j^*A^{p-j}\).
The spectral projections of \(AR^{-1}\) commute with the coefficients, so each summand uses the scalar test at another \(p\)-th root.
The same calculation applies to \(Y\) with exponent \(q\).
In C1870's cyclic example the difference \(a(1+a)(1+a^3)\) has a double zero at \(-1\) and only finitely many zeros.
The resulting arc of measure at least a constant times \(\sqrt h\) survives omission of the kernel.

The two cited project arguments supply the indicated interfaces.
I found no missing source identification in these uses.
The inspection used the recorded [affiliated logarithm results](../literature/HS07/Yin_U001.md#affiliated-logarithms) behind the signed permutation comparison and did not re-audit the external proof or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1874 statement](../../claims/Yin_C_A1874_v1.md#statement) | Both tests, cycle identities, distribution, logarithms, kernel, specialization and sharpness. |
| [Finding](#finding) | [C1874 argument](../../claims/Yin_C_A1874_v1.md#argument) | Whole argument from the Borel root through the cyclic example, including both dependency interfaces. |
| [Finding](#finding) | [C1870 comparison](../../claims/Yin_C_A1870_v1.md#decision-reviewed-unitary-comparison) | Positive weights in a bounded operator algebra, polynomial hypotheses and the cyclic double zero. |
| [Finding](#finding) | [C1873 initial input](../../claims/Yin_C_A1873_v1.md#decision-initial) | Cycle laws and application of the commuting factor, punctured bound, kernel and torsion-free Gram formulas. |
