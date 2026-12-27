---
author: Yin
---

# Rank comparison by conjugating a vertex of an amalgam

## Finding

At 2026-12-27T04:11 UTC I independently reviewed for Yin the entire statement and argument of [C2017 v1, initial decision of 2026-12-27T04:09 UTC](../../claims/Yin_C_A2017_v1.md#decision-initial).
I was an isolated agent outside proof development.
I formed my mathematical judgment from the fixed proof, the relevant mathematical inputs and the [A0003 v3 contract](../../tasks/Yin_T_A0003_v3.md#contract), without development discussion, author defenses or prior verdicts.
I then checked the selected decisions and review coverage of the eight direct dependencies.
The proof establishes (2) and (3), including their coefficient and simultaneous choices, the residue criterion, the equivalence for the two closures and the graph product assertions under (4).
I found no unresolved premise for these conclusions.
The criterion leaves open whether every residue has its negative and does not settle the universal deletion question of A0003.

### The two conjugations

The sufficient condition works since \(b\) centralizes every \(s^{-1}ks\) for \(k\in K\), and the three syllables of \(sbs^{-1}\) alternate.
Exchanging the roles gives the other sufficient condition for the first hypothesis.
In \(c=bab^{-1}a^{-1}\) every junction changes sides, so \(c\) has ends \(H,J\).
Inserting \(chc^{-1}\) for \(h\in H\setminus K\) gives a reduced block with both ends in \(H\), even between two \(J\)-syllables.
On \(K\) the two maps agree pointwise.
This proves injectivity onto \(P\).

If a conjugated \(k\in K\) first leaves \(K\) at syllable \(i\), that syllable contributes a single element outside \(K\) on its own side.
The remaining suffix and its inverse alternate around that element, precluding a return.
Applied to \(c\), this gives \(h_0^{-1}Kh_0\subseteq K\), hence \(Kh_0K=h_0K\) without assuming equality of the conjugate subgroups.
For \(t\) outside \(K\cup h_0K\), neither \(t^{-1}Kh_0K\) nor \(Kh_0^{-1}Kt\) meets \(K\).
An expanded block with both exterior \(H\)-syllables has length greater than one, so even simultaneous multiplication at the two ends preserves those sides.
This proves the assertions on \(pt,t^{-1}p\) and on \(t^{-1}pt\) for \(p\in P\setminus K\).
For \(p\in K\) the two one-sided products are still outside \(K\).

Write \(\delta\) for the word denoted by \(d\) in the construction of \(x\).
The four connectors have all prescribed pairs of end sides, and each centralizes \(K\).
For \(k\in K\cap\delta K\delta^{-1}\) the prefix test applies at each \(g_i\).
Inductively the value before the segment is \(k\), its value after \(g_i\) is \(g_i^{-1}kg_i\in K\), and conjugating by \(u_i\) fixes this value.
The last part \(g_i^{-1}\) restores \(k\).
Thus (1) forces \(k=1\), also when every \(g_i\) belongs to \(K\).

The possible obstruction in a reduced product of powers of \(x\) with intervening nonidentity \(p\in P\) is \(t^{-1}pt\in K\setminus\{1\}\).
Conjugating it by \(\delta\) must then leave \(K\), and the suffix argument gives two \(J\)-ends, even for an exit at the final syllable.
In the other case the \(H\)-ends make the whole intervening word reduced with \(J\)-ends.
The seams of powers of \(y\) are \(h_2h_1\) or its inverse, both outside \(K\).
The index bound permits both the choice of \(t\) and avoidance of \(K\cup Kh_1^{-1}\) when choosing \(h_2\).
The exterior one-sided products preserve the adjacent copies of \(\delta^{\pm1}\), so a nonzero power of \(y\) survives.
This proves the free product assertion.
In a reduced word in the extra generators, consecutive different indices leave nonzero intervening powers of \(x\) and each nonzero power of \(p_0\) survives.
The positive exterior indices separate those words from \(P\), giving the required free Haar letters for its group trace.

### The cut and the two rank tests

Each bordering operation replaces a product by a unit pivot with that product recovered by elimination.
Stacking the last two summands also adds an identity, so the resulting rank is \(r+m\) before evaluation and \(\operatorname{rk}A_D+dm\) afterwards.
These operations require only the homomorphism to affiliated matrices.
Formula (4) of C7 v13 applies to the original bounded stack with its two vertex rows and the summed trace.
The graph of \(D\) reduces every diagonal \(K\)-unitary, hence its projection commutes with the generated von Neumann algebra.
Consequently the block action of \(D\) on the input commutes with the amplified cut \(E^{\oplus d}\).
On this cut the second evaluated row is the amplified cut row multiplied by units on both sides, and the first is unchanged under substitution.
The complement contributes at most \(d(l-\mathrm t(E))\).
Adding the two cut ranks gives the upper bound \(d(r+m)\), proving (5) after subtraction.

For \(d\ge2\) the elementary product at one gives \(\operatorname{diag}(b,b^{-1})\).
Its commutator with \(\operatorname{diag}(a,1)\) has entries \(c,1\) in that order.
The partner coordinate can be reused since its endpoint is unchanged.
All inverses are polynomial along this path.
For \(d=1\) factoring off the term of larger modulus gives a norm-convergent inverse series for every permitted parameter.
The triangular inverse blocks in C2009 keep the order of factors and subtract the same integer rank at both endpoints and throughout the permitted set.

Right cosets preserve the rank \(dr\) for the embedded endpoint.
The coefficient of the letter in position \((i,j)\) of \(X\) is column \(i\) of \(A_1\) times the \(j\)-th coordinate functional.
Any nonzero scalar trial subspace admits a nonzero such functional, so the restricted coefficient images span the full column image in affiliated modules.
In C976 (1) the zero trial gives \(k\), and among nonzero trials the minimum is \(dr\) at the full space.
At zero \(B^*A_0=B^*B\) has rank \(dr\).
The polynomial rank estimate in C22 excludes only countably many parameters for either lower bound, even after taking a finite union over inputs.
By (5), the equality \(\operatorname{rk}(B^*A_\lambda)=dr\) forces \(\operatorname{rk}A_\lambda=dr\) and, by faithfulness, injectivity of \(B^*\) on the affiliated image of \(A_\lambda\).
The image of \(B^*\) is the initial support module of \(B\).
Hence \(BB^*A_\lambda X\) retains the full tested rank, including when \(r=0\).
Fixing \(\lambda\) before successive affine interpolations keeps the same single allowed inverse for the whole list.

### Rational operations and graph products

Adjoints give arbitrary row compression.
For a rational input \(Z\), we border inverses and absorb invertible coordinate changes to obtain \(k+h\) compressing rows for \(Z\oplus I_h\).
Along a line to rows with lower right block \(I_h\), generic rank retains both the product rank and invertibility of that block.
For each rank test with affiliated coefficients \(F_i\), the common left weight \((I+\sum_i F_iF_i^*)^{-1}\) makes those coefficients bounded without changing ranks.
Invertible rational blocks have rational inverses by scalar elimination on the Gram matrix, whose leading blocks are units by column injectivity.
Schur elimination thus leaves \(k\) rational rows and subtracts exactly \(h\) from the rank.
For \(C^*\oplus A^*\) the same argument gives \(l\) rows with invertible first block.
Normalizing this block and taking adjoints gives a stack with rows \(C,AV\) of rank \(\min(l,\operatorname{rk}C+\operatorname{rk}A)\).
Subtracting \(\operatorname{rk}C\) gives (3) by restriction to \(\ker C\), and interpolating the stacks gives the common \(V\).

Schur realization changes rank by an integer, so a rational kernel projection supplies the negative residue in \(\mathcal S_G\).
Conversely let \(T\) be the block sum with an opposite-residue witness.
Its integer nullity \(q\) permits \(q\) rational rows \(V\) mapping \(\ker T\) isomorphically onto the free module by (3), with no rows needed for \(q=0\).
Then \(F=T^*T+V^*V\) is a unit.
For \(y=Tx\), subtract from \(x\) the unique kernel column with the same \(V\)-image to get \(F^{-1}T^*y\).
Thus \(TF^{-1}T^*\) is the rational range projection.
Its first block gives the range projection of \(A\), hence \(A^\dagger=A^*(AA^*+I-\operatorname{lp}A)^{-1}\) and \(I-A^\dagger A\) are rational.
Closure under relative inversion gives star regularity, and equality of the two closures supplies every negative by the kernel test.
This argument uses the whole group's monoid and makes no assumption that its residues have finite order.

In the finite graph, \(w\) lies outside the vertex set for \(K\) and (4) makes every vertex in that set commute with \(w\).
The other vertex gives \([H:K]=|G_o|\).
A nonempty remaining set has a boundary edge by connectedness, with outside endpoint different from \(o\).
The vertex amalgam at that endpoint and the commuting retractions restrict the intersection to a proper subset, preserving its description as a finite intersection of conjugates of \(K\).
The empty initial set already gives trivial \(K\).
On a countable graph a finite connected induced subgraph contains the two fixed vertices and every finite rational expression needed for a list.
Retraction proves that the finite subgraph group embeds, and the coset decomposition preserves ranks and invertibility at each operation.
The same \(a,b\) and hence \(c\) work there, and the residue test applies after transfer using the full group.
For a leaf \(w\) the inclusion in (4) is vacuous and a nontrivial torsion-free neighbor has the required order.

### Scope of reused evidence

I checked the selected findings [R304 v3](Yin_R_A0304_v3.md#compatible-hnn-finding), [R1283](Yin_R_A1283_v1.md#finding), [R20 v13](Yin_R_A0020_v13.md#whole-finding), [R1977](Yin_R_A1977_v1.md#finding), [R934](Yin_R_A0934_v1.md#finding), [R53](Yin_R_A0053_v1.md#whole-argument-finding), [R1976](Yin_R_A1976_v1.md#finding) and [R1952](Yin_R_A1952_v1.md#finding) against the uses below.
In particular the [normal-form source in C377 v3](../../claims/Yin_C_A0377_v3.md#normal-form-source) supplies the amalgam reduction rule independently of the special HNN hypotheses.
I relied on the existing source inspections and reviewed results at their recorded scopes, without a new audit of external proofs or of unrelated conclusions in these inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2017 v1 statement](../../claims/Yin_C_A2017_v1.md#statement) | All amalgam hypotheses, (1)–(4), coefficient restrictions, finite lists, residues, closures and countable graph products. |
| [Finding](#finding) | [C2017 v1 argument](../../claims/Yin_C_A2017_v1.md#argument) | Complete word construction, cut estimate (5), both paths, endpoint tests, rational comparison, arithmetic and graph deductions. |
| [Finding](#finding) | [C377 v3](../../claims/Yin_C_A0377_v3.md#decision-reviewed-compatible-hnn) | Reduced alternating words in the amalgam for the two conjugations and the vertex intersections. |
| [Finding](#finding) | [C1330 v1](../../claims/Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Unit pivots and stacking, valid under the evaluated ring homomorphism. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#decision-vertex-graph-ranks) | Formula (4) for the two bounded vertex rows before substitution, with arbitrary edge algebra. |
| [Finding](#finding) | [C2010 v1](../../claims/Yin_C_A2010_v1.md#decision-reviewed-centralizer-comparison) | Commutation via affiliated graphs, elementary polynomial path and finite intersection by vertex retractions. |
| [Finding](#finding) | [C976 v1](../../claims/Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | Formula (1) for distinct free Haar letters to the right of the embedded coefficients. |
| [Finding](#finding) | [C22 v1](../../claims/Yin_C_A0022_v1.md#decision-exposed-coefficients) | Countable exceptional set for polynomial rank tests, including the successive affine choices. |
| [Finding](#finding) | [C2009 v1](../../claims/Yin_C_A2009_v1.md#decision-reviewed-direct-comparison) | Triangular inverse blocks and passage from group-ring row compression to simultaneous rational comparison. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization, rational Gram inversion and the arithmetic implication using (3) on the given group. |
