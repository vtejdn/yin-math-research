---
author: Yin
---

# Independent review of the two translations for compressed walks

## Finding

At 2026-12-29T05:20 UTC I found [C2254 v1](../../claims/Yin_C_A2254_v1.md#statement) **false as stated**.
All three signs in (3) fail already at time zero.
I inspected the entire statement and argument of the 05:17 UTC submission, Git blob `c10223d4a92749c2572cc2f7907d5e7a42cc8dcc`, as an isolated reviewer for Yin with no role in proof development.
I formed my initial findings from the fixed proposal and its mathematical inputs without proposer discussion, defense or earlier review conclusions.
I then checked the relevant scope of R1653 and the source attribution in R1719.
This finding covers neither a repair nor Task completion.

### Failure of the signed estimates

Take the trivial group \(G\), \(T=[1]\), \(n=1\), \(m=4\), \(j=0\) and \(l=0\).
In (2) the zeroth row and zeroth column of \(J\) both have constant entry \(1/2\).
Consequently \(x=d_0(\sum_k w_k)u_0^{-1}/4\), and the ordered pair \((0,v)\) contributes \(1/16\) to \(a_{g_v}\).
No other ordered pair gives this reduced word.
At both designated words,
\[
 a_{g_v}=(B_0)_{g_v}=1/16,\qquad
 (R_1)_{g_v}=-1/16,\qquad
 \mu=1/4,\quad p_0=1,\quad b_0=1/4.
\]
Thus the failure concerns the stated conclusion even for a nonzero rational contraction.

The sign is lost when passing from (10) to (11) and (12).
By (7) the coefficient is **minus twice** the diagonal covariance.
For \(EPE,M\) the block covariance from (8) is
\[
 \frac{c-u}{2c(1-u)}-\frac{\beta_E}{2}
 =\frac{\beta_E u}{2(1-u)}.
\]
It is positive when \(u>0\), and (10) divides it by a positive block size.
For the complementary block the covariance from (9) is \(-y(1-c)/(2(1-u))\), as stated just after (12).
Its sign also changes under (7).
For the full block \(P,A\) the covariance is \(-\mu/2\) by \(PA=0\), giving \(a_{g_v}=\mu/m\).
The coefficient signs in both lines of (14) therefore fail with those in (11) and (12).

### Checks of the construction and trace calculations

The normalized trace pairing against a matrix unit times \(g\) gives the corresponding coefficient entry divided by \(h\).
A common constant unitary conjugates each coefficient matrix and preserves the pairing by cyclicity.
Selfadjointness exchanges coefficients at inverse labels by adjunction, so cyclicity gives symmetric weights, and rational inputs give real rational pairings.
Each summand in (1) is positive in every unitary representation and has augmentation zero.
The multiplier involving \(a\) restricts the directions to its finite support.

The two middle diagonal lists of the dyadic C1693 construction occur only through products of distinct paired letters, which freely generate together with the outside lists.
This verifies the use of normalized matrix freeness after the substitution in (2).
The replacement of the two \(w_v\)'s is invertible with \(w_0,u_0\) fixed, and the conjugates of \(\beta\) are free by reduction of the intervening powers of \(\alpha\).
The embedding over \(G\) preserves the regular trace and norm on right cosets.
The Walsh factors give the rational multiplier \(1/m\), and coordinate projections give diagonal mean \(\mu\).
The first quarter has both leading bits zero, giving \(AP=PA=0\).
The projection onto bit one has the minus sign in (6).
The shift of the middle letters and the character on \(d_i\) leave the marked column fixed and only change signs on other columns.
This works on the subgroup for every choice and ordering of \(Y\).
Inversion pairs the shifted words, verifying reality and (7).

In the formal derivative of a centered alternating word each term has a centered alternating factor of positive length on at least one side.
The geometric weights make the bound \(2l\|A\|\) summable for each \(t>0\).
The corner inverse formula and \(\varphi(AM)=tu\) give (8) on testing with \(P,A\).
The identities \(ET'E=t(E-M)\) and \(PT'=T'P=0\) give (9) after division by \(1-c\) only for \(c<1\).
For (10) the end constants act by scalars on \(H\), and centered block constants between the displayed words remain centered in the full algebra.
In the centered two-factor calculation the scalar parts of the two coordinate projections give \(1/k^2\) before the trace conversion by \(k\).
This verifies the factor \(1/k\), including a singleton block.

### Scope of the remaining estimates

The rectangular resolvent identity and the Schur pivot in (13) use \(t>0\), including when \(Y\) is empty.
The coefficients of \(d_k\) are nonnegative because the two positive corner contractions in their trace commute.
The zero constant term permits the geometric expansions at zero even for \(j+1=m\).
The first coefficient is \(\mu\) for \(k>0\), and \(d_0=0\) handles the empty block.
For zero input the coefficients at the two designated words and all weights vanish.

The product and weight estimates need opposite signs and the two magnitudes, so simultaneous reversal of the two signs does not change those comparisons.
The leading contributions in the two series have magnitudes \(\mu p_l/m\) and \(b_l/m\).
I found no separate defect in the constants of (4) or (5), but the appeal to (3) as written is invalid.
Tracial Cauchy–Schwarz and \(p_{l+1}\le p_l\) supply the upper coefficient bounds.
Parseval gives \(\sum_g |a_g|^2\le1\), and the absolute coefficient sum of each elementary Laplacian is at most four.
The two designated weights use the factor \(\mu^2/m^2\) from \(a\).
The degree-four tree estimate counts \(2\sqrt3\) at each nonroot and \(4/\sqrt3\) at the root, so its lower bound has the stated normalization.

### Separation and source scope

Conjugation by \(\operatorname{diag}(1,a_2)\) acts invertibly on both subrings, preserves all rectangular Hermitian-square comparisons and extends by the same unitary to both completions.
The word traces agree before reduction modulo integers, and the infinite nontrivial conjugacy classes force scalar center in the group factor and its matrix amplification.
The two diagonal entries initially contribute together, giving weight \(1/256\) per nonidentity direction.
After conjugation the entries occur at distinct labels, halving each of the two normalized trace factors and giving \(1/1024\) per direction.
The interval test on the cyclic subgroup has energy tending to zero, whereas \(a_1\) and \(a_2a_1a_2^{-1}\) generate freely and give a positive regular lower bound.
This separation holds at the stated ungraded scope without distinguished internal matrix units.

I checked the word convention against the recorded inspection of Voiculescu Section 5.3 and the tree normalization against C1759 and the recorded source check in R1719.
The proposal supplies the required trace cancellation and tree inequality locally.
I found no unresolved source premise at those interfaces and did not re-audit the original papers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2254 v1 statement](../../claims/Yin_C_A2254_v1.md#statement) | All definitions, quantifiers, rational construction, (3)–(5) and the separation assertion, with a counterexample to (3). |
| [Finding](#finding) | [C2254 v1 argument](../../claims/Yin_C_A2254_v1.md#argument) | Whole argument including (6)–(14), the failed covariance signs, the tree comparison and the ungraded witness. |
| [Finding](#finding) | [C1693 decision](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Normalized freeness from constant matrices for arbitrary discrete groups. |
| [Finding](#finding) | [C1693 construction](../../claims/Yin_C_A1693_v1.md#dyadic-sizes-and-short-words) | Dyadic diagonal lists, Walsh averaging and substitution of the paired middle letters. |
| [Finding](#finding) | [R1653](Yin_R_A1653_v1.md#finding) | Existing inspection of C1693 matrix freeness and the dyadic embedding at the invoked scope. |
| [Finding](#finding) | [C1258 v2](../../claims/Yin_C_A1258_v2.md#compatible-spaces-examples-and-streamlined-valuations) | Unit scale, compatible comparisons and transport of valuation constraints. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#noncommutative-spaces-and-the-two-principal-examples) | Example B and the rectangular row and column conventions referenced by C1258. |
| [Finding](#finding) | [Voi99 U003](../literature/Voi99/Yin_U003.md#liberation-derivation-and-gradient) | Outer bimodule word rule and the limit of its formal use in (8). |
| [Finding](#finding) | [C1759](../../claims/Yin_C_A1759_v1.md#fixed-columns-and-their-supports) | Normalization of the degree-four tree inequality only. |
| [Finding](#finding) | [R1719 source check](Yin_R_A1719_v1.md#source-attribution) | Recorded identification and normalization of the uniform walk on two free generators. |
| [Finding](#finding) | [Kes59](../../literature/pdf/Kes59.pdf#page=12) | Theorem 3, (4.5)–(4.6), for attribution via R1719 only. |
