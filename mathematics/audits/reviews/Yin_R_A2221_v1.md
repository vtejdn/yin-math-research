---
author: Yin
---

# Independent recheck of the signed coefficients of the two compressed walks

## Finding

At 2026-12-29T05:23 UTC I found the full [C2254 v2 statement](../../claims/Yin_C_A2254_v2.md#statement) and [argument](../../claims/Yin_C_A2254_v2.md#argument) correct at Git blob `30930bc12ad2c82111007de4c6922ab91b41a9c9`.
I reviewed the proof in isolation for Yin and took no part in developing or correcting it.
I formed my findings from the fixed v2 mathematics, the v1 statement and formulas, and the mathematical inputs, without proposer discussion or earlier review conclusions.
I then compared the correction note and [R2220](Yin_R_A2220_v1.md#finding) with my calculations and consulted the applicable parts of [R1653](Yin_R_A1653_v1.md#finding) and [R1209 v2](Yin_R_A1209_v2.md#finding).
This finding covers the entire v2 proof and the counterexample to v1, with no Task completion assessment.

### Coefficients and free coordinates

The normalized trace pairing with a matrix unit times \(g\) recovers the corresponding coefficient entry up to the factor \(1/h\).
Common constant unitary conjugation preserves the pairing in (1), and inversion of the label conjugates it by selfadjointness and cyclicity.
Rational inputs give real rational entries and weights.
Each summand has zero augmentation and is a nonnegative multiple of a Hermitian square in every unitary representation.
The common finite set of allowed directions comes from the support of \(a\), with no requirement that every allowed weight be nonzero.

In C1693 the paired products of the two middle diagonal lists are free together with the outside lists by reduced word cancellation.
Replacing those products by the \(w_i\) preserves the joint trace with \(G\), so normalized matrix freeness applies to the algebra containing both \(A\) and \(P\).
The two Walsh factors give coefficients with denominator dividing \(m\), and all factors are unitary.
The two substitutions for \(w_v\) are invertible with \(u_0,w_0\) fixed.
Between successive distinct indices the conjugates of \(\beta\) leave a nonzero power of \(\alpha\), giving the asserted free embedding over \(G\).
Right cosets preserve the regular action, and testing coordinate projections gives the common diagonal trace \(\mu\).

Both leading bits vanish on the first \(n\le m/4\) coordinates, so \(AP=PA=0\) for each chosen bit.
The bit-one indicator is half the difference of the constant function and its Walsh character, giving the minus sign in (6).
Shifting \(w_k\) by \(q\) and applying the stated character to the \(d_i\) cancels the left sign diagonal on \(W\) and leaves the right one.
This action on the subgroup fixes the marked column and only changes signs on \(Y\), for every selection and order.
The words in (6) form one orbit closed under inversion, so the common coefficient is real and the diagonal covariance in (7) equals \(-U_{g_v}/2\).

### Two corner traces and the sign correction

For \(t>0\) we have \(0<M\le E\) on the corner, with \(\varphi(M)=c-u>0\) and \(\varphi(AM)=tu\).
Each outer derivative term of a centered alternating word has a centered alternating factor of positive length on at least one side.
The product trace therefore vanishes termwise, and \(\sum_l 2l\|A\|z^l\) is finite for \(z=(1+t)^{-1}\), justifying differentiation of the inverse series.
For \(U=P\) the term \(\varphi(PMA)\) vanishes by cyclicity, while for \(U=A\) the terms multiplying \(\varphi(M)\) combine to \(\varphi(T')\).
These give both equalities in (8).
Subtracting \(\varphi(ET'E)=tu\) from \(\varphi(T')\) gives \((1-c)y\).
The identity \(PT'=T'P=0\) leaves \(\varphi(PET'E)=t(c/2-\varphi(PM))\) for the mixed complementary trace, giving (9) with \(c<1\).

In (10) the end constants act by scalars on \(H\), and the intervening centered block constants are centered in the full matrix algebra.
The alternating word expansion therefore gives freeness in the compressed trace, extending to the stated norm limits.
For centered \(U,V\) only the scalar parts of both coordinate projections survive, contributing \(1/k^2\) before conversion from the block trace to the diagonal trace by multiplication by \(k\).
This also gives the correct covariance for \(k=1\).

The decisive conversion from a block covariance to the coefficient is multiplication by \(-2/k\).
For the block of \(Z\), (8) gives covariance \(\beta_E u/(2(1-u))\) with \(k=mc\), yielding the negative sign in (11).
For the complement of the block of \(Y\), (9) gives covariance \(-y(1-c)/(2(1-u))\) with \(k=m(1-c)\), yielding the positive sign in (12).
For \(P,A\) on the full block the covariance is \(-\mu/2\), giving \(a_{g_v}=\mu/m\) and covering the empty \(Y\) case directly.

**C2254 v1 is false as stated.**
I checked the [counterexample in v2](../../claims/Yin_C_A2254_v2.md#correction-of-the-individual-signs) against the [v1 statement](../../claims/Yin_C_A2254_v1.md#statement).
For the trivial group \(G\), \(T=[1]\), \(n=1\), \(m=4\), \(j=l=0\), the zeroth row and column of \(J\) give \(x=d_0(\sum_k w_k)u_0^{-1}/4\).
Only the ordered pair \((0,v)\) in \(x^*x\) gives \(g_v\).
Thus \(a_{g_v}=(B_0)_{g_v}=1/16\) and \((R_1)_{g_v}=-1/16\) at both words, with \(p_0=1\) and \(b_0=\mu=1/4\).
All three signs in v1 (3) fail and the corrected bounds hold with equality.

### Every time step and the Laplacian

The rectangular resolvent identity in (13) gives the same \(B\) as the last Schur pivot minus \(t\), and the last diagonal entry of the scaled inverse is \(t(t+B)^{-1}\).
The expansions at zero thus have means \((1-z)\sum_l p_lz^l\) and \((1-z)\sum_l b_lz^l\).
For \(k>0\) each \(d_k\) has linear coefficient \(\mu\) and nonnegative coefficients because \(EAE\) and its corner complement are commuting positive contractions.
The denominators in (14) have constant term one, including when \(j+1=m\).
The two prefactors contribute \(\mu/m\) at degree one to the negated \(R\) series and \(1/m\) at degree zero to the \(B\) series, respectively.
This proves (3) at each index, including \(j=0\) with \(d_0=0\).
At zero input the coefficients at both marked words and all weights vanish.

Both individual signs change from v1, leaving the product in (4) unchanged.
Tracial Cauchy–Schwarz bounds the two arbitrary coefficients by \(p_{l+1}\le p_l\) and \(b_l\).
Each designated weight is at least \((\mu/m)^2\mu p_l b_l/m^2\).
The degree-four tree counts \(2\sqrt3\) at a nonroot and \(4/\sqrt3\) at the root, so the two free directions alone supply the lower bound in (5) on every right coset.
Parseval gives \(\sum_g |a_g|^2=\tau(a^2)\le1\), and each elementary Laplacian has absolute coefficient sum at most four, giving the upper bounds.

### Ungraded example and sources

Conjugation by \(\operatorname{diag}(1,a_2)\) has integral inverse and preserves the rectangular comparisons by carrying their square witnesses along at every matrix size.
It preserves the valuation constraints by substitution and extends to both completions, with equality of word traces already before denominator clearing and reduction.
The infinite nonidentity conjugacy classes force scalar center in the group von Neumann algebra and its matrix amplification.
In the first column both diagonal entries contribute to each normalized trace factor, giving \((1/16)^2=1/256\) per direction.
After conjugation each label sees just one entry, giving \((1/32)^2=1/1024\).
The boundary to volume ratio on cyclic intervals tends to zero, whereas \(a_1,a_2a_1a_2^{-1}\) generate freely and give a strictly positive regular lower bound.
The separation concerns the specified ungraded data without distinguished internal matrix units.

I found no missing source input or attribution.
The recorded inspection of Voiculescu Section 5.3 supplies the outer word convention, with the trace cancellation and limiting calculation justified locally.
I checked Kesten's Theorem 3 directly on printed page 347, where (4.5)–(4.6) at \(h=2\) give uniform step weight \(1/4\) and spectral radius \(\sqrt3/2\), matching C1759 after scaling by four.
The tree inequality is also proved locally.
I did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2254 v2 statement](../../claims/Yin_C_A2254_v2.md#statement) | All hypotheses, graded coefficients, rational basis, signed estimates (3), bounds (4)–(5) and the ungraded separation. |
| [Finding](#finding) | [C2254 v2 argument](../../claims/Yin_C_A2254_v2.md#argument) | Whole proof including (6)–(14), both covariance conversions, boundary cases, operator estimates and integral conjugation. |
| [Finding](#finding) | [C2254 v2 correction](../../claims/Yin_C_A2254_v2.md#correction-of-the-individual-signs) | Direct verification of the time-zero counterexample to v1 and its effect on the individual signs, product and Laplacian. |
| [Finding](#finding) | [C2254 v1 statement](../../claims/Yin_C_A2254_v1.md#statement) | Refutation of all three signs in (3) at both words for the prescribed scalar input and comparison of (4)–(5). |
| [Finding](#finding) | [C2254 v1 formulas](../../claims/Yin_C_A2254_v1.md#from-a-block-trace-to-the-marked-column) | Original signs in (11), (12) and the ensuing series (14). |
| [Finding](#finding) | [R2220](Yin_R_A2220_v1.md#finding) | Prior v1 objection and time-zero counterexample compared after the independent calculation. |
| [Finding](#finding) | [C1693 decision](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Normalized freeness of the conjugate algebra from constant matrices. |
| [Finding](#finding) | [C1693 dyadic basis](../../claims/Yin_C_A1693_v1.md#dyadic-sizes-and-short-words) | Paired middle letters, Walsh factors and trace preservation. |
| [Finding](#finding) | [R1653](Yin_R_A1653_v1.md#finding) | Existing verification of normalized matrix freeness and dyadic substitutions. |
| [Finding](#finding) | [C1258 v2](../../claims/Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations) | Unit scale, compatible comparisons and transport of valuation constraints. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#noncommutative-spaces-and-the-two-principal-examples) | Example B and its two rectangular square comparisons. |
| [Finding](#finding) | [R1209 v2](Yin_R_A1209_v2.md#finding) | Scope of existing coverage of the compatible space definitions and the C1186 interface. |
| [Finding](#finding) | [Voi99 U003](../literature/Voi99/Yin_U003.md#liberation-derivation-and-gradient) | Section 5.3 outer product rule at the level of formal words. |
| [Finding](#finding) | [Kesten](../../literature/pdf/Kes59.pdf#page=12) | Direct inspection of Theorem 3, (4.5)–(4.6), for the two-generator normalization. |
| [Finding](#finding) | [C1759](../../claims/Yin_C_A1759_v1.md#fixed-columns-and-their-supports) | Scaling the uniform walk to the degree-four adjacency operator. |
