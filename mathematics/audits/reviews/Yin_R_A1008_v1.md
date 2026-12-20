---
author: Yin
---

# Extreme Taylor lifts, their limiting rank and their least denominators

## Finding

At 2026-12-20T22:32 UTC I completed the initial independent review for Yin of the full [statement](../../claims/Yin_C_A1049_v1.md#statement) and [argument](../../claims/Yin_C_A1049_v1.md#argument) of [C1049 v1 registered at 2026-12-20T22:29 UTC](../../claims/Yin_C_A1049_v1.md#decision-initial).
I worked in a separate agent context and took no part in developing the proof.
I received the fixed claim, the applicable rules and human scope, with access to the named mathematical inputs and the Task contracts cited below.
I checked the claim and its dependencies before comparing the findings on those dependencies.
I received no development discussion, author defense or prior verdict on C1049.

**Mathematical conclusion.**
The argument establishes the single-block assertion, all three conclusions for the chain and the criterion for a common finite denominator.
I found no missing inference at the stated cardinalities.
The maximality assertion singles out the maximal extension dominating \(r\) in the fiber over \(r|_R\).

### The central variable

C1023 forces agreement on all matrices over \(A\), so C982 applies to \(A\to C=B_L(E)\) and \(A\to A[u]\).
In the resulting coproduct the rank of a matrix of null entries is bounded by the sum of their ranks.
Thus quotienting by the null ideal preserves both prescribed ranks.
Writing \(v\) for the image of \(u\), the rank of the commutator of \(v\) with the image of \(c-c'\) is bounded by twice the rank of \(c-c'\) in \(C\).
Faithfulness in the quotient gives a closed commutant preimage in \(C\).
If a member of this preimage is a unit of \(C\), its inverse also maps to an element commuting with \(v\).
C1023 gives generation inside \(C\) itself, so no regularity of either \(A\) or the quotient is needed.
The resulting map from \(C[u]\) preserves the prescribed rank on \(A[u]\) by pullback.
Since \(C\) is simple regular and complete with center \(L\), C1020 gives uniqueness at fixed restriction to \(L[u]\).

The product inequality gives \(0=\rho(u^n)\ge 1-n(1-\rho(u))\).
At equality the lower bounds for the two ranks sum to one, while \(u^j u^{n-j}=0\) bounds their sum above by one.
In a nonzero rectangular matrix over \(L[u]/(u^n)\) the nonzero entry of least order divides every entry.
Clearing by invertible operations and iterating down to a zero or empty block therefore determines the rank from these powers.
Every matrix in the quotient lifts to a polynomial matrix, so the preceding restriction argument applies.
In the power basis multiplication by \(u^j\) has \(n-j\) identity entries on a shifted diagonal.
Dividing by \(n\) gives the desired values and normalization in every characteristic, including \(n=1\).
The unique maximizer of the affine \(u\)-coordinate is extreme.

### The two scalar actions and the limit

By [C1024](../../claims/Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) the center assumption in C1042 gives a simple complete regular \(E\).
For C1047 the fields are \(\mathbb Q\subset\overline{\mathbb Q}\subset\mathbb C\), and the chosen \(x\) is transcendental over the middle field.
The Taylor map agrees with the constant action on \(\mathbb Q\), which suffices for the tensor product defining \(S\).
Only in the target coefficients do the two copies of \(x\) agree, leaving \(u\) as the image of \(b_0\).
For \(m<n\) the coefficient in the recovery of the constant \(z\) is
\[
  \partial^m z\sum_{j=0}^m\frac{(-1)^j}{j!(m-j)!}.
\]
It equals \(z\) at \(m=0\) and vanishes otherwise.
Together with \(E\) and \(u\) these constants generate the entire target.

Actual multiplication over \(F\) gives the unique coefficient rank by C1023.
Ordering inputs and outputs by the powers of \(u\) gives exactly the lower triangular blocks of C1047 with divisor \(n\).
On \(R\) this is diagonal repetition.
In a convex splitting each positive-weight term vanishes on the kernel of \(\Psi_n\), hence is independent of every choice of matrix lifts by the entry bound.
Surjectivity therefore gives a splitting of the extreme quotient rank.
C1042 carries the resulting extreme point to a face of the full space on \(T\).

For each fixed \(n\) the limits of ranks of powers on \(B\) detect precisely nonvanishing under ordinary multiplication.
By C1034 this gives the unit mass at its kernel and \(Pr_n=r\).
C1047 gives monotone convergence to \(Mr\) on \(T\), and the inverse homeomorphism of C1042 gives convergence on \(S\).
Although \(b_0\) need only belong to \(S\), the respective values \(1-1/n\) and \(1\) distinguish all restrictions by injectivity.
For each fixed \(b\in B\) the common series either vanishes or has some finite order \(l\), giving eventual values zero or \(1-l/n\), respectively.
The zero and one pattern in the limit forces a unique residue rank by [C1034](../../claims/Yin_C_A1034_v1.md#description-of-the-closed-face), hence extremality and \(P(Mr)=Mr\).
This uses no continuity of \(P\).

### Tracial realizations and cardinality

Take the von Neumann algebra generated by the representation, equivalently by the image of \(R\) since the extension is complex linear.
Normalization and faithfulness force the image of the unit to be the identity.
The two actual star-regular closures have faithful ranks agreeing on every \(R\)-matrix.
The isomorphism at the start of the proof of C1045 extends entrywise to their completions by the sum of the entry error bounds.
For each image \(y\) of an element of \(F\), both \(y\) and \(y^*\) commute with the generators.
Thus \(h=(I+y^*y)^{-1}\) and \(yh\) are bounded central operators, and \(h\) is injective.
Consequently \(y=(yh)h^{-1}\) is affiliated with the center.
Each \(b\) uses only finitely many such elements with ordinary complex coefficients.
Its image is normal, so squaring preserves its support and C1034 fixes this unique lift under the integral rank map.
The argument uses no joint law, so the countability hypothesis for that construction in C1045 is unnecessary here.
It excludes every finite \(r_n\) with \(n>1\) since \(Pr_n=r\ne r_n\).

### Rank groups and the group application

Expansion gives one inclusion of rank groups on \(S\), and \(u^{n-1}X\) has exactly one possible nonzero block \(X\) for every rectangular coefficient matrix.
Surjectivity gives the converse, hence \(\Lambda(\widehat r_n)=\Lambda(s_A)/n\), with \(\widehat r_1=\widehat r\).
C1040 applies over \(\mathbb Q\) with the epic map \(R\to D\), dense inclusion \(D\to E\) and second algebra \(\mathbb C\).
Its matrix differences approximate every lifted value by elements of the restricted rank group, giving equality of closures.
If a subgroup containing \(1\) lies in \(D_0^{-1}\mathbb Z\), its least positive element is \(1/d\) for some \(d\) dividing \(D_0\), and \(d\) is its least denominator.
A discrete closure equals the subgroup.
Scaling the closure by \(1/n\) thus multiplies the least denominator by \(n\), and cannot turn an infinite denominator into a finite one.

For algebraic \(F\) the finite number field stages split over \(\mathbb C\) by evaluation at the distinct roots of the minimal polynomial of a primitive element.
Coordinatewise inversion on the nonzero coordinates gives \(b=b^2c\) already at the stage of \(b\).
Thus all square identities hold and every prime quotient is a field.
C1042 identifies the resulting extreme residue ranks at maximal ideals with coefficient conjugates since \(F\) is countable.
Coefficient automorphisms permute all matrices, so all these ranks have the original value set.
In the transcendental case either \(r\) already lacks a finite denominator or the least denominators of the finite extreme lifts are unbounded.

For any ICC group the Fourier coefficients of a central bounded operator are square summable and constant on conjugacy classes, forcing scalarity even for an uncountable group.
Thus C1024 applies and the group basis gives \(T=\mathbb CG\).
This is a result on the rank spectrum of [A0009](../../tasks/Yin_T_A0009_v1.md#contract).
It establishes neither occurrence of a transcendental scalar in this group setting nor failure of a denominator bound for the canonical rank in [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).
I make no Task completion assessment.

### Source coverage

I compared the unchanged coverage of [R940](Yin_R_A0940_v1.md#finding), [R979](Yin_R_A0979_v1.md#finding) and [R982](Yin_R_A0982_v1.md#finding) for amalgamation, central polynomials and scalar extension, [R993](Yin_R_A0993_v1.md#finding), [R999](Yin_R_A0999_v1.md#finding) and [R1001](Yin_R_A1001_v1.md#finding) for the measure and restriction arguments, [R1004](Yin_R_A1004_v1.md#finding) for the two closures and [R1006](Yin_R_A1006_v1.md#finding) for the derivation and the Taylor limit.
I checked the [characteristic-zero separability statement](../../literature/pdf/The26b/09GZ--20261220.html#09H0) and [Lemma 9.19.1](../../literature/pdf/The26b/030N--20261220.html#030N) in the retained Stacks Project selections of 20 December 2026.
I accept [JZ19, Proposition 6.1, Corollary 6.2 and Theorem 6.3](../literature/JZ19/Yin_U001.md#epic-rank-linearization) and [AP18, §7.2](../literature/AP18/readme.md#central-spectral-variables) at the recorded uses for the actual closures, supports and affiliated products.
I found no outstanding source issue at these uses and did not re-audit the full external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1049_v1.md#statement) | All fields and lengths in (1), the entire chain and its limit, tracial exclusion, (2), the common denominator criterion and ICC scope. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1049_v1.md#argument) | Whole proof including amalgamation, both scalar actions, extreme points, central powers, arbitrary cardinality and both directions of the group comparison. |
| [Finding](#finding) | [C1023](../../claims/Yin_C_A1023_v1.md#statement) | Unique coefficient rank, complete simple regular ring with center \(L\), generation under closure and inversion. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#the-extension) | Common rank for both unital maps over \(A\). |
| [Finding](#finding) | [C1020](../../claims/Yin_C_A1020_v1.md#central-restriction) | Injectivity of the restriction from \(C[u]\) to \(L[u]\). |
| [Finding](#finding) | [C1042](../../claims/Yin_C_A1042_v1.md#statement) | Face, affine order homeomorphism, coefficient conjugates and the ICC case. |
| [Finding](#finding) | [C1047](../../claims/Yin_C_A1047_v1.md#statement) | Prescribed derivative, factorial normalization, restriction and increasing limit over the rationals. |
| [Finding](#finding) | [C1034](../../claims/Yin_C_A1034_v1.md#statement) | Power tests, uniqueness at scalar zero and one values, extremality and normality. |
| [Finding](#finding) | [C1045](../../claims/Yin_C_A1045_v1.md#passing-to-the-joint-variables) | First paragraph only, checking the extension and central affiliation without a cardinality restriction. |
| [Finding](#finding) | [C1040](../../claims/Yin_C_A1040_v1.md#arbitrary-other-factors) | Equality of closed rank groups for the canonical tensor maps. |
| [Finding](#finding) | [The26b](../literature/The26b/readme.md#yin-on-finite-field-extensions) | Separability and primitive elements for number fields. |
| [Finding](#finding) | [C1024](../../claims/Yin_C_A1024_v1.md#the-initial-ring-and-its-extensions) | Completeness and simplicity of \(E\) and the ICC center test. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#epic-rank-linearization) | Epicity and agreement of the two star-regular closures over \(R\) with matrix ranks. |
| [Finding](#finding) | [AP18](../literature/AP18/readme.md#central-spectral-variables) | Bounded transforms and normal affiliated powers. |
