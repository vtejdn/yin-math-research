---
author: Yin
---

# Separating cosets by commuting operators and reducing sums of virtually nilpotent inverses

The main agent for Yin developed this proof on 14 December 2026 UTC for [S25](../strategies/Yin_S_A0025.md#powers-of-the-error-in-a-modular-inverse), [S13](../strategies/Yin_S_A0013.md#rational-coefficients-and-subgroup-cosets) and the [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract) questions.
The [modular argument of C581](Yin_C_A0581_v1.md#reduction-modulo-an-integer) left open the case of nonsummable inverses on abelian groups with large intersections.
In [C582](Yin_C_A0582_v1.md#several-subgroups-in-an-arbitrary-ambient-group) one can sometimes work in larger groups to separate the terms.
Here each coset has its own equation over a larger group.
All these equations use commuting maps, so a product of the maps eliminates the other terms even on unbounded operators.
Inside each remaining subgroup we use the same maps on a division ring, including in positive characteristic.

## Statement

### Disjoint unions in the affiliated algebra

Let \(G\) be any discrete group.
Use left convolution, its regular trace and the actual inclusions of the affiliated rings \(U_H=L^0(\mathcal N(H))\) for subgroups \(H\le G\).
For a left coset \(C=gH\) set \(U(C)=gU_H\).
For two finite lists of left cosets \(C_i,E_j\) of arbitrary subgroups of \(G\),
\[
 \left(\bigcup_i C_i\right)\cap\left(\bigcup_j E_j\right)=\varnothing
       \quad\Longrightarrow\quad
      \left(\sum_i U(C_i)\right)\cap\left(\sum_j U(E_j)\right)=0.       \tag{1}
\]
Intersections within a list are unrestricted.
No integrability of the summands is required.
For example if \(\sum_i g_i x_i\) with \(x_i\in U_{H_i}\) belongs to \(\mathbb C G\), its group support is contained in \(\bigcup_i g_i H_i\).

### Intersections for rational coefficients

If \(H\) is finitely generated torsion-free nilpotent, write \(D_k(H)\) for the division ring of fractions of \(kH\) for \(k=\mathbb Q,\mathbb C\), or a prime field of positive characteristic.
We will prove the required facts about these rings below.
In characteristic zero the rings are the actual division closures in \(U_H\).
For \(C=gH\) write \(D_k(C)=gD_k(H)\), as a vector space with the indicated translation.
The same notation applies to the groups with an infinite cyclic series specified below.

For finitely many cosets \(C_i=g_i H_i\) of finitely generated torsion-free nilpotent subgroups in **any** \(G\) and \(k=\mathbb Q,\mathbb C\), every relation
\[
                        \sum_i x_i=0,\qquad x_i\in D_k(C_i)              \tag{2}
\]
is a sum of the following relations.
For \(C_i\cap C_j=y(H_i\cap H_j)\ne\varnothing\), put any element of \(D_k(C_i\cap C_j)\) in slot \(i\), its negative in slot \(j\) and zero elsewhere.
The same assertion holds with every term and every transfer integral at a given prime in the sense defined below for \(k=\mathbb Q\).
If the ambient group is itself finitely generated torsion-free nilpotent, the same pairwise description holds for relations inside \(D_{\mathbb F_p}(G)\).

### Modular inverses

Let \(m\ge2\) and denote reduction modulo \(m\) by a bar.
Take finitely many virtually nilpotent subgroups \(H_i\) of an arbitrary \(G\).
Take square matrices \(A_i\) over \(\mathbb ZH_i\) with \(\bar A_i\) invertible over \((\mathbb Z/m\mathbb Z)H_i\).
Take compatible integral group-ring matrices \(B_i,C_i',D\) over \(G\).
Then \(A_i\) are invertible over \(U_{H_i}\) and
\[
              \sum_i B_i A_i^{-1} C_i'=D
       \quad\Longrightarrow\quad
              \sum_i\bar B_i(\bar A_i)^{-1}\bar C_i'=\bar D .             \tag{3}
\]
There are no restrictions on any of the intersections between conjugates of the subgroups.

In particular let \(X,Y\in M_n(\mathbb ZG)\) satisfy \(\bar X\bar Y=I_n\ne\bar Y\bar X\).
For every \(l\ge1\) the subgroup
\[
         \left\langle\operatorname{supp}\big((I_n-XY)^l\big)\right\rangle \tag{4}
\]
is **not virtually nilpotent**.
Support here is the union of the supports of the entries.
This is a restriction on all integral lifts, including the ones used for [prime powers in C465](Yin_C_A0465_v1.md#prime-powers-on-the-original-group).
It gives no universal rate for the growth of those supports or the logarithmic integrals in A0006.

## Argument

### A commuting family from coset spaces

For a finite list \(g_iH_i\) use the free abelian group \(A\) with basis \(z_{i,dH_i}\) over all the labelled left coset spaces \(G/H_i\), written multiplicatively.
Use the semidirect product \(A\rtimes G\) for the left permutation action on these spaces.
Write \(z_i=z_{i,H_i}\), \(z_i'=z_{i,g_iH_i}\).
On the affiliated ring of this larger group put
\[
                         \partial_i T=Tz_i-z_i'T .                       \tag{5}
\]
The maps commute, since the right multipliers commute with one another, as do the left multipliers.
Every \(h\in H_i\) fixes \(z_i\) under conjugation.
Thus \(z_i\) commutes with the whole of \(U_{H_i}\) by spectral calculus, and \(\partial_i\) kills \(g_i U_{H_i}\).
All equalities use the affiliated algebra and [actual subgroup inclusions](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).

For a common solution \(T\) of any list of the individual equations \(\partial_i T=0\), the bounded operator \(V=T(1+T^*T)^{-1/2}\) satisfies all those equations.
Indeed \(z_i,z_i'\) are unitary and \(T^*T\) commutes with each \(z_i\).
The right multiplier in this formula has an affiliated inverse.
In the square-summable Fourier coefficients of \(V\), the equation \(V=z_i' V z_i^{-1}\) makes the coefficients constant on the orbits
\[
                (a,g)\longmapsto(z_i' a (g z_i^{-1}g^{-1}),g).
\]
When \(g\notin g_i H_i\), the translation in \(A\) is nontrivial and all such orbits are infinite.
Hence the coefficients vanish there.
Two equations for disjoint cosets have trivial joint kernel.

Use a separate label for each member of each list in (1).
The product of the maps from one list annihilates its sum.
For a fixed member of the other list, all these maps are injective on the kernel of that member and preserve it.
Their product is therefore injective on that kernel.
Now every map of the second list is injective on the kernel of the first product and preserves it.
This proves (1), with an empty product interpreted as the identity.
For the support consequence, move the monomials inside the union to the left as singleton cosets and apply (1) to the remaining ones.

### Division rings and coefficient maps

Call a series in a group \(H\) an infinite cyclic series here if
\[
                       1=H_0\lhd H_1\lhd\cdots\lhd H_s=H
                     \quad\text{with }H_i/H_{i-1}\cong\mathbb Z .
\]
Thus \(H\) is poly-infinite cyclic, allowing \(s=0\).
Every subgroup has such a series by intersection, deleting repetitions.
In particular \(H\) is locally indicable, since the last nonzero image in such a series for a nontrivial subgroup maps onto an infinite cyclic group.

Use a field \(k\) and a field \(F\) of rational functions over \(k\) in commuting independent variables permuted by \(H\).
We also allow \(F=k\).
Write \(F*H\) for finite sums \(\sum_h a_h h\) with \(h a=h(a)h\) for \(a\in F\), using the given action.
For \(H\) with an infinite cyclic series this is a left and right Ore domain.
Here and below the resulting division ring is denoted by \(D_F(H)\), with the action understood.
We give details to ensure that the coefficient extractions also work in prime characteristic.

Proceed along the series.
For \(L\lhd H\) with quotient generated freely by \(tL\), the conjugation by \(t\) acts also on \(D_F(L)\) by the fraction rule.
The ring \(F*H\) lies in the skew Laurent polynomial ring over \(D_F(L)\) in \(t\).
This is a domain by the extreme term and has common nonzero right multiples of any two nonzero elements.
After multiplying each on the right by a suitable power of \(t\), take polynomials of degrees at most \(d\).
The right linear map \((u,v)\mapsto a u-b v\) on two polynomial spaces of degree at most \(d\) has image in a space of dimension \(2d+1\), less than the source dimension \(2d+2\).
A nonzero kernel vector gives the required multiple.
The left argument is identical with the sides interchanged.
In the resulting identities for elements of \(F*H\), clear the finitely many right denominators of the multipliers by using right coefficients in \(D_F(L)\), or left denominators using left coefficients.
This proves both Ore assertions and identifies the two fraction division rings, since each generates the other under division.

Equivalently the fractions embed in the skew Laurent series in \(t\), expanded with exponents bounded below.
Nonzero polynomials invert there by a geometric series after removing the first term.
Common denominators show that equality is preserved and reflected, as in the [cyclic argument of C513](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant).
For every subgroup \(J\le H\), the fractions \(D_F(J)\) embed by the same rule, since the original finite sums inject.
The inclusion from \(D_k(H)\) into \(D_F(H)\) is also given by fractions.

In characteristic zero with \(k=\mathbb Q,\mathbb C\) take the variables from (5), using the action restricted to \(H\).
The group \(A\rtimes H\) is locally indicable by projection to \(H\) or containment in \(A\).
By [JZLA20, Corollary 6.3](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) its division closure over the complex numbers is a division ring.
The ring \(F*H\) embeds there, since one can clear a common left denominator in \(kA\) and distinguish the remaining terms on the group basis.
Here \(F=k(A)\) is the field of rational functions in the basis of \(A\).
The fraction construction therefore gives the actual division closure over \(k\) of \(k[A\rtimes H]\), and the scalar coefficient version gives the actual \(D_k(H)\) in \(U_H\).
This argument concerns only the subgroup under consideration.

Suppose \(K\le H\) admits a finite chain up to \(H\) in which each step is either of finite index or normal with infinite cyclic quotient.
We shall use the following facts for \(D_F(H)\).

* A finite-index step \(L\le H\) gives the direct sum \(\bigoplus_s sD_F(L)\) over left cosets \(sL\).
  The sum is direct by clearing one right denominator and using the original group degrees.
  It contains \(F*H\) and is stable under its left multiplication.
  Each nonzero element of \(F*H\) acts injectively and hence surjectively on this finite-dimensional right space.
  The sum thus contains all left fractions.
* A normal step with infinite cyclic quotient gives coefficients \(t^j x_j\), \(x_j\in D_F(L)\), by the Laurent series just described.
  In both cases each coefficient extraction preserves left and right multiplication by \(F\) when the selected term retains its representative.
  Both constructions restrict to the corresponding ones for \(k\) by uniqueness of the decomposition or of the series.

For a prescribed coset \(sK\), follow its containing cosets down the chain.
After each extraction strip off the left representative, continuing with the corresponding translated coset in the next group, then restore all representatives.
This gives an \(F\)-bimodule projection \(P_{sK}\) onto \(sD_F(K)\) that takes \(D_k(H)\) into \(sD_k(K)\).
Indeed the left scalar is conjugated by the inverse of each stripped representative and restored upon multiplication back.
The map fixes its stated range since each selected term already lies in the selected summand at every step.
There is no assertion of independence of the chosen chain.

### One equation and then a product of equations

For a single lamp label let \(\alpha,\beta\) be positions in its coset space and write
\[
              \partial T=Tz_\alpha-z_\beta T,\qquad
              S=\{h\in H:h\alpha=\beta\}.
\]
Suppose first that \(\beta\notin H\alpha\).
Then the kernel of \(\partial\) on \(D_F(H)\) is zero.
Indeed descend the infinite cyclic series, using all the coefficients at each step.
For a term \(s u\), with \(u\) over the lower group \(L\), the equation reads \(u z_\alpha=z_{s^{-1}\beta} u\).
The positions still belong to disjoint \(L\)-orbits.
At the bottom distinct variables in the field \(F\) have nonzero difference.
This proves the assertion because all the coefficient families are injective taken together.

If \(S=sK\) is nonempty and \(K\) has a chain as above, the kernel of \(\partial\) on \(D_F(H)\) is exactly \(sD_F(K)\).
At a step down the chain, all cosets except the one containing \(S\) have the disjoint-orbit property after translation, so all those terms vanish.
Continuing gives containment in \(sD_F(K)\).
Conversely \(K\) fixes \(z_\alpha\), so all its fractions commute with this variable.
This proves the assertion in both directions.

Consider now finitely many such maps \(\partial_j\) on \(D_F(H)\) with separate labels, where each nonempty \(S_j=s_j K_j\) has a chain of the indicated kind from \(K_j\) to \(H\).
For \(f\in D_k(H)\) we have
\[
       \left(\prod_j\partial_j\right) f=0
           \quad\Longleftrightarrow\quad
                    f\in\sum_{j:S_j\ne\varnothing}s_j D_k(K_j).           \tag{6}
\]
To see this, remove the factors with empty \(S_j\) by injectivity.
Write the product as \(\partial_1 Q\).
If it kills \(f\), then \(Qf\in s_1D_F(K_1)\).
The projection \(P=P_{s_1K_1}\) commutes with \(Q\), being an \(F\)-bimodule map.
Hence \(Q(f-Pf)=0\), while \(Pf\in s_1D_k(K_1)\).
Induction proves necessity, starting with the empty product.
Commutativity and the individual equations prove sufficiency.
In particular if \(f\in kH\) is in this sum, its support is in the union of the \(S_j\).
On the term of degree \(h\) the product of the maps multiplies the coefficient on the left by
\[
                       \prod_j (z_{j,h\alpha_j}-z_{j,\beta_j}).          \tag{7}
\]
This is nonzero off the union, even over a prime field.

### Chains for nilpotent groups

We give the elementary group arguments to specify exactly which inclusions can be used in (6).
A finitely generated nilpotent group \(N\) has a finite central series with cyclic factors, finite or infinite.
In the lower central series \(\gamma_1=N,\ \gamma_{i+1}=[N,\gamma_i]\), the quotient \(\gamma_{i+1}/\gamma_{i+2}\) is central in \(N/\gamma_{i+2}\).
The commutator on \(N\times\gamma_i\) is therefore multiplicative in both variables modulo \(\gamma_{i+2}\), by the two commutator product identities.
It factors through the abelianization in the first variable and through \(\gamma_i/\gamma_{i+1}\) in the second.
Starting at \(N/\gamma_2\), this proves finite generation of all the abelian factors.
It also proves that if \(N/\gamma_2\) is finite then all factors and \(N\) are finite.
Refine the factors by successive generators to obtain the asserted central series.
All subgroups are finitely generated, by intersection with that series.

If \(N\) is torsion-free and nontrivial, its infinite finitely generated abelianization has an epimorphism onto \(\mathbb Z\) by [Hungerford, II, Theorem 2.1](../literature/pdf/Hun74.pdf#page=102).
The kernel in \(N\) has fewer infinite factors in the intersected central series.
Indeed at the first increase to a nonzero image in \(\mathbb Z\), the cyclic factor maps onto an infinite cyclic group and its kernel is zero.
Every other intersected factor embeds into the old factor.
Inducting on the number of infinite factors gives an infinite cyclic series for \(N\), since a torsion-free finite group is trivial.

Even with torsion, \(N\) has a finite-index subgroup with an infinite cyclic series.
Induct on the length of the series with cyclic factors, using its penultimate term \(L\).
For a finite last factor the result for \(L\) suffices.
For an infinite last factor choose a finite-index subgroup \(P\le L\) with an infinite cyclic series.
The intersection \(P_0\) of all subgroups of \(L\) of that index is characteristic and has finite index.
Indeed each such subgroup is a point stabilizer for a permutation action of that degree, with only finitely many choices of images of a generating tuple.
Now \(P_0\le P\), and the subgroup generated by \(P_0\) and a lift of the last generator has an infinite cyclic series and finite index in \(N\).

Finally for **every** \(K\le N\), use the ascending central series with cyclic factors just constructed, say \((Z_j)\), and take the groups \(K Z_j\).
Conjugation by \(K Z_{j+1}\) preserves \(K Z_j\) by centrality modulo \(Z_j\).
The factor is a quotient of \(Z_{j+1}/Z_j\), giving exactly the steps required in (6).
This applies in each of the subgroups used below.

### Relations and intersections

For (2) fix slot \(i\) and in (5) take the product over \(j\ne i\).
It kills \(x_i\) by the relation.
Strip off \(g_i\) on the left and restrict to the extension by \(H_i\) acting on **all** the lamp variables.
The source position for \(j\) is \(H_j\), and the target position is \(g_i^{-1}g_j H_j\), both in \(G/H_j\).
Thus the tests on \(H_i\) use the sets
\[
           S_j=\{h\in H_i:g_i h\in C_j\}
                        =g_i^{-1}(C_i\cap C_j).                        \tag{8}
\]
In each nonempty case the subgroup is \(H_i\cap H_j\).
The equalities after stripping the representative hold in \(D_F(H_i)\) by its actual embedding.
Apply (6) to write \(x_i\) as a sum of terms on the pairwise intersections.
Transfer each one to the corresponding other slot.
This leaves a relation with one fewer slot.
Induction proves (2), and a single slot with zero sum has zero entry.

The same proof in any characteristic works in \(D_k(H)\) for cosets of subgroups of a group \(H\) with an infinite cyclic series, provided each \(H_i\cap H_j\) has the specified chain up to \(H_i\).
Here one embeds \(D_k(H)\) into \(D_F(H)\) for the action on the coset variables in \(H\).
The actual calculation after stripping \(g_i\) lies in the embedded \(D_F(H_i)\) by the fraction rule.
In particular this proves the algebraic assertion for a finitely generated torsion-free nilpotent ambient group in characteristic \(p\).
No affiliated algebra in positive characteristic is used.

### Integrality of the transfers

Fix a prime \(p\).
For a group \(H\) with an infinite cyclic series, define \(v\) on \(\mathbb Q H\) to be the minimum \(p\)-adic valuation of its coefficients, with value \(+\infty\) at zero.
It is multiplicative in additive notation, since after scaling both inputs to value zero their reductions have nonzero product in the domain \(\mathbb F_p H\).
Thus it extends to the fractions by subtraction.
For completeness, write right fractions \(a b^{-1}\), \(b\ne0\).
A common nonzero right multiple of two denominators represents both fractions with a common denominator, which proves well-definedness and the inequality for sums.
To multiply \(a b^{-1}\) by \(c d^{-1}\) for nonzero \(c\), take \(b u=c w\ne0\).
The product is \(a u(d w)^{-1}\), giving the asserted rule.

The ring \(O(H)=\{f:v(f)\ge0\}\) has a surjective reduction homomorphism
\[
                         O(H)\longrightarrow D_{\mathbb F_p}(H)          \tag{9}
\]
with kernel \(pO(H)\).
Scale a fraction by a central power of \(p\) to give its denominator value zero.
Reduce numerator and denominator, inverting the latter.
For two such denominators the common multiple can also be scaled to value zero, so both new right multipliers have value zero.
This proves independence and additivity.
In the product calculation normalize \(w\) to have value zero, so \(v(u)=v(c)\ge0\).
Reducing \(bu=cw\) gives multiplicativity, including when \(v(c)>0\).
Arbitrary residue fractions lift by lifting their finite numerators and denominators.
The kernel follows directly from the valuation.
All these constructions respect subgroup inclusions and translation by group elements, which have value zero.
For a coset \(C=gH\) write \(O(C)=gO(H)\).

Now take finitely many cosets \(S_j=s_j K_j\) **inside a finitely generated torsion-free nilpotent group \(H\)**.
We have
\[
        O(H)\cap\sum_j D_{\mathbb Q}(S_j)=\sum_j O(S_j).                  \tag{10}
\]
Indeed for \(f\) on the left choose \(a\ge0\) with \(p^a f=\sum_j u_j\) for \(u_j\in O(S_j)\).
If \(a>0\), the reductions of the \(u_j\) form a relation in \(D_{\mathbb F_p}(H)\).
By the algebraic assertion after (8) it is a sum of pairwise transfers.
Lift each transfer in its actual intersection using (9), with opposite signs in the two slots.
Subtracting the lifts leaves a sum still equal to \(p^a f\) with every entry in \(p O(S_j)\).
Divide by \(p\) and repeat.
This proves (10).
Applying it at each step of the elimination of (2) proves the assertion there about integral transfers.

### Matching a prescribed polynomial modulo a prime power

Let \(f\in O(H)\) and let \(P\in\mathbb ZH\) satisfy \(v(f-P)\ge a\), where \(a\ge1\).
Assume as in (10) that \(f\in\sum_j D_{\mathbb Q}(S_j)\).
Then its polynomial residue has support in \(\bigcup_j S_j\), and we can split \(f\) with the **same prescribed polynomial residues** distributed over those cosets.

To prove this choose an integral decomposition by (10).
Modulo \(p\), (9) gives a decomposition of \(P\bmod p\) in the corresponding spaces of residue fractions.
The support test (7) over \(\mathbb F_p\) puts its nonzero coefficients in \(\bigcup_j S_j\).
Lift this residue to an integral polynomial \(P_0\) on the union.
Now \(p^{-1}(f-P_0)\) belongs to the left side of (10), and is congruent to \(p^{-1}(P-P_0)\) to valuation at least \(a-1\).
Iteration gives \(P_*\) on the union with \(P_*\equiv P\bmod p^a\).
Distribute its monomials among any containing cosets, getting a sum \(\sum_j P_j\).
The element \(p^{-a}(f-P_*)\) still belongs to the left side of (10).
Decompose it by (10) and add \(p^a\) times each piece to \(P_j\).
This gives a splitting \(f=\sum_j f_j\) with \(v(f_j-P_j)\ge a\).

Consequently for a relation (2) with \(x_i\in O(C_i)\) and integral polynomials \(P_i\) on \(C_i\) satisfying \(v(g_i^{-1}(x_i-P_i))\ge a\), we have
\[
                               \sum_i P_i\equiv0\pmod{p^a}              \tag{11}
\]
in the group ring of **the original arbitrary group**.
Indeed (6) and (8) put the selected coefficient on a sum of intersections.
The preceding splitting after translation transfers it to the other slots together with polynomial residues whose sum equals the selected polynomial modulo \(p^a\).
Induct on the number of slots as before.
In the final zero slot the congruence is just the minimum coefficient valuation.
The proof never uses a valuation on an ambient ring over \(G\).

### Integral matrices and the forward product

First take \(H\) finitely generated torsion-free nilpotent and \(A_0\) a square matrix over \(\mathbb ZH\) invertible modulo \(p^a\).
The matrix has an inverse over \(O(H)\).
Indeed its image under (9) is invertible.
Choose a unit pivot by permuting rows and columns, using that elements of value zero have their inverses in \(O(H)\).
The remaining square block after elimination still has invertible reduction by ordinary block operations over the residue division ring.
Induction gives the assertion.
For any integral lift \(B_0\) of the inverse modulo \(p^a\) we have
\[
                        A_0^{-1}-B_0=A_0^{-1}(I-A_0 B_0)
                                       \in p^a M_n(O(H)).              \tag{12}
\]
The inverse agrees with the affiliated one by the actual embedding.

For each \(H_i\) in (3) we may first restrict to the subgroup generated by the supports of \(A_i\) and its modular inverse.
It is finitely generated and virtually nilpotent.
A nilpotent subgroup of finite index is finitely generated by the finite coset rewriting argument, taking the finitely many corrections made when multiplying representatives by generators.
By the preceding group argument choose a subgroup \(L_i\) of finite index with an infinite cyclic series inside this nilpotent subgroup.
It is torsion-free by successive extension.
Use the [finite-index representation and first column of C581](Yin_C_A0581_v1.md#commensurate-subgroups-and-cyclic-coefficients) on left cosets of \(L_i\).
This represents \(A_i\) and its modular inverse in larger size over \(L_i\) and commutes with reduction.
For each prime power \(p^a\) exactly dividing \(m\), the represented inverse exists by (12), which implies injectivity and dense range for the original regular operator by the coset decomposition of its Hilbert space.
Its affiliated inverse is represented by that same inverse, since the finite-index representation preserves affiliated operations.

Thus every entry of \(A_i^{-1}\) is a sum of terms \(s f\) for the representatives \(s\) and \(f\in O(L_i)\) from the first coset column.
Each \(f\) has a polynomial residue modulo \(p^a\) given by the corresponding entry of the represented modular inverse.
A term of the full expression is a multiple of
\[
                        b s f c=b s c\,(c^{-1}f c),\qquad b,c\in G .
\]
Changing group labels by conjugation preserves the valuations and the residue identities by the fraction formula.
We therefore have a relation (2) entrywise, with the negative of the right side included as singleton terms.
Equation (11) gives the claimed equality modulo \(p^a\).
Doing this for every prime divisor gives (3) by integer divisibility coefficient by coefficient.

For (4) put \(Z=I_n-XY\), \(Y_l=Y\sum_{j=0}^{l-1}Z^j\), \(A_0=XY_l=I_n-Z^l\).
If the support subgroup in (4) were virtually nilpotent, the calculation for (3) would give \(A_0^{-1}\), since \(\bar A_0=I_n\).
Now \(X(Y_l A_0^{-1})=I_n\) implies \(Y_l A_0^{-1}X=I_n\) by equality of the initial and final support traces in the finite matrix algebra.
Indeed the range support of \(X\) is full, so its initial support is full too and the affiliated inverse is unique.
Applying (3) gives \(\bar Y\bar X=I_n\), since \(\bar Y_l=\bar Y\).
This proves (4).

The search on 14 December 2026 UTC covered restrictions on the support of a one-sided inverse, group rings in positive characteristic and finite-index subgroups of nilpotent groups.
The group series and the coset arguments here were proved directly.
The external analytic input is used at the [locally indicable scope checked for JZLA20](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof).
No identification of all affiliated operators with rational fractions is made.

## Current assessment

[Selected decision](#decision-reviewed-coset-equations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:02 |
| status | open |
| reason | The commuting equations, rational transfers, integral splitting and modular conclusion await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Disjoint unions for arbitrary subgroups, pairwise transfers for the specified rational cosets, prime integrality, algebraic version, modular inverse implication and all powers of the error. |
| argument | [Argument](#argument) | Whole proof including (5)–(12), both uses of a larger group, the finite-index and cyclic steps, nilpotent series, residue fractions and the prime power induction. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated subgroup inclusions and ordinary support properties. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.3 for the locally indicable extension in characteristic zero. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | II, Theorem 2.1, p. 76 for the infinite abelianization. |
| dependency | [C581](Yin_C_A0581_v1.md#commensurate-subgroups-and-cyclic-coefficients) | Finite-index representation and the first coset column in (12) there. |
| support | [C513](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant) | Common denominator comparison with skew Laurent series. |
| support | [C582](Yin_C_A0582_v1.md#several-subgroups-in-an-arbitrary-ambient-group) | Earlier comparison at a prime and grouping the cosets after conjugation. |
| support | [C465](Yin_C_A0465_v1.md#prime-powers-on-the-original-group) | Geometric series of error powers in successive lifts. |

### Decision reviewed-coset-equations

| Field | Value |
| --- | --- |
| date | 2026-12-14T09:39 |
| status | proved |
| reason | The lamp equations have trivial joint kernel for disjoint cosets even on unbounded operators. The coefficient projections on the subgroup fractions commute with the other equations, and lifting the transfers over the residue field proves the prime power step. The comparison with C465 applies to the starting square pair only, without an assertion for its later rectangular error. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Disjoint unions for arbitrary subgroups, pairwise transfers for the specified rational cosets, prime integrality, algebraic version, modular inverse implication and all powers of the error. |
| argument | [Argument](#argument) | Whole proof including (5)–(12), both uses of a larger group, the finite-index and cyclic steps, nilpotent series, residue fractions and the prime power induction. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Affiliated subgroup inclusions and ordinary support properties. |
| dependency | [JZLA20](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Corollary 6.3 for the locally indicable extension in characteristic zero. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | II, Theorem 2.1, p. 76 for the infinite abelianization. |
| dependency | [C581](Yin_C_A0581_v1.md#commensurate-subgroups-and-cyclic-coefficients) | Finite-index representation and the first coset column in (12) there. |
| support | [C513](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant) | Common denominator comparison with skew Laurent series. |
| support | [C582](Yin_C_A0582_v1.md#several-subgroups-in-an-arbitrary-ambient-group) | Earlier comparison at a prime and grouping the cosets after conjugation. |
| support | [C465](Yin_C_A0465_v1.md#prime-powers-on-the-original-group) | Geometric series of error powers in successive lifts. |
| support | [Rob96](../literature/pdf/Rob96.pdf#page=148) | Sections 5.2.5–6, 5.2.17–18, 5.2.20 and 5.4.15(i) on pp. 131–132, 137 and 153, for the group series proved here, as checked in R529. |
| review | [Independent finding R529](../audits/reviews/Yin_R_A0529_v1.md#finding) | All cases of (1)–(4) at the stated subgroup scopes, both characteristic calculations, the nilpotent series, all inverse steps and the scope of C465. |
