---
author: Yin
---

# Review of the common kernel in a three-column signed Gram string

## Finding

On 2026-12-29T10:11 UTC I independently reviewed the whole [initial proposal of C2302 v1](../../claims/Yin_C_A2302_v1.md#decision-initial) for Yin.
I worked in an isolated agent context, had no part in developing the proof and received the fixed proposal and its necessary inputs without development discussions, author defenses or prior review findings.
All three conclusions follow under the stated hypotheses.
I checked the four accepted inputs at the uses below, without a new audit of their full proofs, external sources or Task completion.

### Spectral comparison and the next subgroup

The infinite string supplies injectivity and mass comparable to \(1/t\) by C2074.
Under either hypothesis on \(K\), C2242 gives a finite omitted-zero logarithm for \(D\), so its cancellation estimate gives \(I-Q\in\mathcal I\).
In particular \(Q\ne0\), and \(P\) itself qualifies by taking \(D=C\).
For \(E_L S\le c S\), positivity bounds \(\|E_L S x\|^2\) by \(c\|S\|\langle Sx,x\rangle\).
Right compression preserves the resulting error estimate here because \(E_L S Q=E_L S-E_L S(I-Q)\).
Since \(P,Q\) are over \(K\le L\), taking \(E_L\) in C2242 (7) gives (5) after compression by \(Q\).
The image under \(Q\) of the common good space retains dimension at least a constant times \(1/t\).
Injectivity on \(Q\) puts that mass strictly above zero at exponentially small scales, forcing divergence.

For the reverse comparison with \(W\), the discarded input cut for the dagger costs at most its trace by the rank bound on its composite with \((I-Q)Z\).
Every upper coordinate removed by projecting off \(\ker W\) belongs to \(\ker(QZQ)\) and is orthogonal to the original \(x\).
The projected lift thus remains bounded below by one and has the same output under \(W\).
Letting the loss tend to zero at each fixed \(s\) proves the positive singular mass comparison even for singular compressions.

C2075 gives the required order bound for \(H\) and places \(R_0 K\) inside \(H_{j+1}\).
For \(L=R_0 K\), applying \(E_L\) to \(Y\le m E_{R_0}Y\) fixes its right side, giving the bound for \(S\) by Gram comparability.
Omitting any surviving involution would leave a rational lift over a virtually cyclic quotient, contradicting divergence for \(P\).
The positive odd expressions for both inverses and the formula for \(v^2\) give all even words.
The sign descends modulo \(K\) and is nontrivial on \(u\), proving the equality and index in (1).

### Mixed products and dimensions

Assuming \(QX(I-Q)XQ=0\), the four distinct cosets separate the products as in (6).
Then \(E\perp F\), \(ME\subset F\) and \(M^*F\subset E\) give \(UE\perp F\).
The two positive operators \(M^*M,MM^*\) preserve \(E,F\), respectively, and their product in either order equals \(U^2\) since \(M^2=(M^*)^2\).
This gives \(U^n E\perp F\) for every \(n\).
The two reducing summands therefore each retain at most one mixed product besides \(U\).
Each rational lift uses at most two involutions modulo \(K\), so its finite integral of \(\log^-\) bounds the corresponding integral on its summand, contradicting (5) after addition.
This works for every admissible \(Q\), including \(P=I\) if \(C=0\).
Invariance under either \(X\) or \(X^*\) would force vanishing.

For abelian \(K\), C513 gives injectivity and finite logarithm for nonzero denominators.
The localized row module thus contains the original module faithfully.
Field rank gives integer traces, and stacking cleared relations with \(D\) cannot lower the minimal trace, proving (7) for a single choice of \(Q\) across levels.
Conjugation by \(g^{-1}\) and \(h^{-1}\) converts the relations on the two opposite columns into the left nullspaces in the proof.
Equality of these nullspaces gives equal ranges, with positive rank by (2) and the two upper bounds from the projections.
At full input rank the common span is both \(gW_0\) and \(hW_0\), hence equals \(W_0\) by the equation for \(\xi\).

For a nontrivial finite cyclic image the sum of conjugate characters is nonzero on \(x^n\) by torsion-freeness and extends by the given normal forms.
Thus C513 applies to every \(\langle K,s\rangle\).
A dependence between translates in distinct cosets would give, after clearing denominators, a nonzero scalar that can be canceled.
Independence thus forces finite order \(n\le p\).
Right multiplication by a nonzero element of the span of the \(n\) powers is injective and left \(F_0\)-linear, hence surjective.
The conjugation and power relations supply the division ring action on \(W_0\), so \(n\mid p\).
The element of order four then excludes \(p=1\), which would force full input rank.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2302_v1.md#statement) | Exact index and all admissible kernels under either normal subgroup hypothesis, with the additional range, rank and divisibility conclusions for abelian coefficients. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2302_v1.md#argument) | Whole proof including the singular lift, separation of mixed products and localized action. |
| [Finding](#finding) | [C2242](../../claims/Yin_C_A2242_v1.md#decision-reviewed-common-coefficients) | Selection, sign and coset structure, small-space estimates, subgroup logarithms and compressed square. |
| [Finding](#finding) | [C2074](../../claims/Yin_C_A2074_v1.md#decision-reviewed-repeated-gram) | Infinite-string injectivity, Gram comparison and spectral mass. |
| [Finding](#finding) | [C2075](../../claims/Yin_C_A2075_v1.md#decision-reviewed-subgroup-descent) | Least subgroup, order bounds, descent and sign character. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division and logarithms over locally indicable groups for denominators and cyclic extensions of \(K\). |
