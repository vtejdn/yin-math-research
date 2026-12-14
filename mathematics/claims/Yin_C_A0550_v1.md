---
author: Yin
---

# Composition factors and widths in finite degree lattices of a convex jump

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S26](../strategies/Yin_S_A0026.md#route).
At an abelian upper subgroup [C528](Yin_C_A0528_v1.md#factoring-over-finite-sets-of-degrees) uses irreducible factors of Laurent polynomials.
We replace them by classes of right modules detected by cyclic localizations.
A single direction chosen for the module suffices to find all its factors.
This also gives uniqueness of the logarithmic weight constructed in [C526](Yin_C_A0526_v1.md#invariance-under-the-ambient-group) on the coefficient ring.
We characterize intersections of the induced multisets by conjugacy in the enlarged group.

## Statement

Let \(N<H\) be a [convex jump](Yin_C_A0525_v1.md#finitely-many-jumps) in a bi-ordered group \(G\).
Write \(\chi:H\to\Lambda\subset\mathbb R\) for the quotient map followed by an order embedding of \(H/N\) with image \(\Lambda\).
Also write \(\chi\) for the inclusion of a subgroup of \(\Lambda\) in \(\mathbb R\).
Use the division rings \(D_P=D_{\mathbb C}(P)\) in the [ordered series and affiliated realizations](Yin_C_A0517_v1.md#from-ordered-series-to-the-analytic-rank).
For each **finitely generated** \(L\le\Lambda\) put
\[
  H_L=\chi^{-1}(L),\qquad K=D_N,\qquad
  S_L=K*L\subset F_L=D_{H_L}.
\]
Thus \(S_L\) consists of finite sums of terms \(a h\) for \(a\in K,\ h\in H_L\), with degree \(\chi(h)\) and the multiplication in \(F_L\).
The lifts of different degrees need not commute.
All enlargements \(L\le L'\le\Lambda\) in this statement have \(L'\) finitely generated.

Write \(S=S_L\) and consider finitely generated torsion right \(S\)-modules, with torsion meaning that every element is killed on the right by a nonzero ring element.
For a primitive \(\psi:L\to\mathbb Z\), meaning a surjection, use
\[
 A=S_{\ker\psi},\qquad D=F_{\ker\psi},\qquad
 T_\psi=D[t,t^{-1};\operatorname{Ad}_t],\qquad M_\psi=M\otimes_S T_\psi ,
 \qquad \psi\chi(t)=1,\quad t\in H_L .
\]
Call \(M\) **negligible** if every \(M_\psi\) vanishes.
Identify modules modulo negligible modules by finite chains of maps in either direction with negligible kernel and cokernel.
Call \(M\) **simple modulo negligible modules** if it is non-negligible and for every submodule \(V\) of \(M\) either \(V\) or \(M/V\) is negligible.
Write \(\mathscr P_L\) for the classes of these simple objects.
A direct sum description modulo negligible modules uses the same identification.
For a ring isomorphism \(\beta\) write \(\beta_* M\) for transport to the target, with right action \(m\cdot b=m\beta^{-1}(b)\).

1. Every such \(M\) has a finite filtration with negligible or simple factors in this sense.
   Discarding the negligible factors gives a well-defined multiset on \(\mathscr P_L\), denoted by \([M]\) in the free abelian group \(\mathbb Z^{(\mathscr P_L)}\).
   This assignment is additive in short exact sequences and every isomorphism-invariant additive function to an abelian group factors uniquely through it.
   For **any** \(\psi\), a class \(P\in\mathscr P_L\) localizes to zero or an ordinary simple right \(T_\psi\)-module.
   This gives a bijection from the surviving classes to the simple \(T_\psi\)-modules up to isomorphism.
   The composition factors of \(M_\psi\) are the surviving factors of \(M\), with multiplicities.

2. There is a surjective homomorphism
   \[
        \partial_L:F_L^\times\longrightarrow\mathbb Z^{(\mathscr P_L)},
        \qquad \partial_L(p)=[S/pS]\quad(0\ne p\in S).
                                                                    \tag{1}
   \]
   For a full square matrix \(B\) over \(S\), meaning invertible over \(F_L\), one has \([\operatorname{coker} B]=\partial_L(\operatorname{Det} B)\) using free columns and the [Dieudonné determinant](Yin_C_A0517_v1.md#statement).
   In particular the values on principal cyclic quotients determine every additive function above.

3. There are unique nonnegative real additive functions \(d_\chi,W_\chi\) on these modules with
   \[
   \begin{aligned}
    d_\chi(S/pS)&=\ell_{H_L}(p)-\ell_{H_L}(\operatorname{in}_\chi p),\\
    W_\chi(S/pS)&=\max\chi(\operatorname{supp}_L p)
                  -\min\chi(\operatorname{supp}_L p).
   \end{aligned}                                                    \tag{2}
   \]
   Here \(\ell\) is the [ordinary logarithmic Fuglede–Kadison determinant](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) with the regular trace, \(\operatorname{supp}_L\) lists occupied degrees and \(\operatorname{in}_\chi\) takes the whole lowest homogeneous term.
   On \(F_L^\times\), applying these functions to (1) gives the same logarithmic difference and the extension of width by differences on fractions.
   One has \(W_\chi(M)=0\) exactly on negligible modules.
   Thus
   \[
                         a(P)=d_\chi(P)/W_\chi(P)\ge 0
                         \qquad(P\in\mathscr P_L)                    \tag{3}
   \]
   is well defined.
   Both functions are invariant under twists by unitary characters of \(L\).
   Conjugation by \(j\in N_G(H)\) carrying \(L\) to \(r_jL\) by the dilation \(r_j>0\) preserves \(d_\chi\) and multiplies \(W_\chi\) by \(r_j\).

4. Induction \(M\mapsto M\otimes_{S_L}S_{L'}\) is exact and preserves negligibility and both weights.
   It takes (1) to \(\partial_{L'}\) on \(F_L^\times\).
   For a primitive \(\psi':L'\to\mathbb Z\), the localization of the induced module at \(\psi'\) vanishes if \(\psi'|_L=0\).
   If \(\psi'|_L=b\psi\) with \(b>0\) and \(\psi\) primitive, the localization is
   \[
       M_\psi\otimes_{T_\psi} T_{\psi'},\qquad
       \dim_{F_{\ker\psi'}}(M_\psi\otimes_{T_\psi}T_{\psi'})
                       = b\,\dim_D M_\psi.                         \tag{4}
   \]

5. If \(L\) is a direct summand of \(L'\), induction of \(P\in\mathscr P_L\) gives one simple class with multiplicity one.
   In general it gives, modulo negligible modules, a nonempty finite direct sum of simple objects.
   The distinct classes form one orbit under characters of \(L'/L\) of finite order and all have the same multiplicity.
   Each factor has ratio (3) equal to \(a(P)\), also after further enlargement.
   In (4) they either all survive or all vanish according as \(P_\psi\ne0\) or \(P_\psi=0\).
   Two classes \(P,Q\in\mathscr P_L\) acquire a common simple factor over \(S_{L'}\) if and only if
   \[
                    Q=(\operatorname{Ad}_h)_*P
                    \quad\text{for some } h\in H_{L'}.              \tag{5}
   \]
   In that case the induced multisets coincide.

## Argument

### Choosing one direction for a finite set of modules

Use [C526 on the coefficient domain](Yin_C_A0526_v1.md#cosets-and-the-coefficient-domain) inside \(H_L\), taking \(H_L\) itself as ambient group.
The subgroup \(N\) is still normal and convex there.
Throughout the proof, a module finite over a ring means a finitely generated module over that ring.
The ring \(S\) is a two-sided Noetherian Ore domain with fraction division ring \(F_L\), and the torsion modules considered here form a Serre class.
These assertions also hold for the kernels of the primitive characters.
For \(L=0\) the ring is \(K\), and the only torsion module is zero, so we may assume positive rank when choosing a direction.

By [cyclic localization in C526](Yin_C_A0526_v1.md#cyclic-comparisons-on-torsion-modules) extension to \(T_\psi\) is exact.
It uses only right denominators in \(A\setminus\{0\}\).
In fact \(S\otimes_A D\to T_\psi\) is an isomorphism of left \(S\), right \(D\) bimodules by the powers of \(t\), and \(M_\psi=M\otimes_A D\) as right \(D\)-spaces.
Each \(T_\psi\)-submodule of \(M_\psi\) is the localization of its preimage in \(M\), since every element can be brought into the image of \(M\) by multiplying on the right by such a denominator.

Write \(n_\psi(M)=\dim_D M_\psi\).
For \(0\ne p\in S\),
\[
                  n_\psi(S/pS)=\max\psi(\operatorname{supp}_L p)
                                  -\min\psi(\operatorname{supp}_L p). \tag{6}
\]
Indeed the different \(L\)-degrees in a fixed \(\psi\)-degree remain independent over \(K\).
Normalize \(p\) by right multiplication by a power of \(t\) to have extreme \(\psi\)-degrees \(0,w\).
The nonzero extreme coefficients are units over \(D\), so right multiples of \(p\) reduce any term of degree outside \([0,w-1]\) into this interval modulo \(pT_\psi\), first removing negative and then high degrees.
Any nonzero multiple has width at least \(w\), since both extreme degrees add under multiplication.
This proves (6), including the unit case \(w=0\).
Every \(M\) is a quotient of a finite direct sum of such cyclic modules by choosing a nonzero annihilator for each generator.
Hence \(n_\psi\) is finite and additive, and \(M_\psi\) has finite length.

For any finite list of modules choose a single primitive \(\psi\) separating the degrees in each of these finitely many annihilators.
The excluded conditions are finitely many proper linear hyperplanes in real coordinates on the dual of the free abelian group \(L\).
Choose a nonzero rational point outside them, clear denominators and divide by the positive generator of the image.
Now each extreme coefficient of each annihilator is already a unit over \(A\), being a single homogeneous term after removing the power of \(t\).
The same reductions give finite generation of the original modules over \(A\).
All their \(S\)-subquotients are then finitely generated over \(A\) by Noetherianity.

### Vanishing and simple factors

For an \(S\)-module \(U\) put \(I(U)=U\otimes_A S\) using its restriction to \(A\).
We have an exact sequence
\[
  0\longrightarrow I(U)\xrightarrow{\delta} I(U)
     \xrightarrow{\epsilon} U\longrightarrow 0,\qquad
  \delta(u\otimes s)=ut^{-1}\otimes ts-u\otimes s,\quad
  \epsilon(u\otimes s)=us.                                         \tag{7}
\]
The first term in \(\delta\) is balanced since \(at^{-1}=t^{-1}(tat^{-1})\) for \(a\in A\).
As additive groups identify the summand \(U\otimes_A At^k\) with \(U\) by multiplication.
Then \(\delta\) shifts a finitely supported sequence one place and subtracts the input, while \(\epsilon\) sums it.
The shift difference is injective since its kernel consists of constant sequences of finite support.
Modulo its image every sequence is equivalent to its sum placed at index zero, proving exactness.

If \(U\) is finite over \(A\) and \(U_\psi=0\), it is \(A\)-torsion by clearing denominators in \(U\otimes_A D\).
Then \(I(U)\) is finitely generated torsion over \(S\), since each inducing generator has a nonzero annihilator in \(A\).
Here and below the same argument works for induction along any lattice inclusion, using the Ore property to preserve torsion under sums and right multiples.
By (7) **every** additive function with values in an abelian group vanishes on \(U\).
In particular all \(n_\varphi(U)\) vanish, so \(U\) is negligible.
Consequently whenever \(M\) is finite over \(A\), negligibility on all its subquotients is detected by \(\psi\) alone.
This proves universal vanishing on negligible modules by choosing a suitable \(\psi\) for each.

For such a choice, lift a composition series of \(M_\psi\) to \(M\) by preimages, including the negligible kernel at the bottom.
Each successive nonzero localized factor is simple, so every corresponding factor upstairs is simple modulo negligible modules by the detection just proved.
Conversely for any simple class representative and **any** primitive direction every localized submodule comes from a submodule upstairs.
Thus its localization is simple or zero, and this result respects the identification by chains of maps.

If \(U,V\) represent simple classes and their localizations are isomorphic and nonzero for one \(\psi\), pull the graph of an isomorphism back to \(U\oplus V\).
This submodule localizes to the graph by clearing denominators.
Both projections have images with nonzero localization, hence negligible cokernels by simplicity.
Their kernels are submodules of \(V,U\), respectively, with zero localization, hence negligible since the ambient simple objects survive.
This identifies \(U,V\) modulo negligible modules.
Every simple \(T_\psi\)-module occurs this way.
It is a cyclic quotient by a nonzero maximal right ideal, since \(T_\psi\) itself has a proper nonzero right ideal generated by \(t-1\).
By the right division in C526 the maximal right ideal is principal, and a right denominator changes its generator into some \(0\ne p\in S\) without changing the ideal over \(T_\psi\).
The filtration of \(S/pS\) therefore has exactly one surviving simple factor.

For any two filtrations of \(M\) as in part 1 use a single direction making \(M\) finite over \(A\).
This identifies all their non-negligible factors with the ordinary simple factors of \(M_\psi\).
For clarity, the [Schreier refinement argument](../literature/pdf/Hun74.pdf#page=136) applies to two submodule chains \(U_i,V_j\) increasing from zero to \(M_\psi\).
Filter \(U_i/U_{i-1}\) by the images of \(U_i\cap V_j\), and interchange the two chains for the other filtration.
The matching subquotients are both
\[
       (U_i\cap V_j)/
          \big((U_{i-1}\cap V_j)+(U_i\cap V_{j-1})\big)
\]
by the kernels of the natural maps.
A simple factor has only one nonzero piece.
This gives multiset independence, first downstairs and then upstairs by the graph argument.
Splicing filtrations proves additivity.
Maps with negligible kernel and cokernel have equal multisets at their ends by additivity, so the multiset respects the stated identification.
The same is true of every additive function by (7), and summing its values on the factors gives the asserted unique factorization.

### Generating all classes by principal cyclic quotients

For \(p,q\ne0\) the filtration by \(pS/pqS\) gives \([S/pqS]=[S/pS]+[S/qS]\).
This extends to (1) by taking differences on right fractions.
Indeed a common right multiple of two denominators makes the numerators equal for equal fractions, proving independence.
To multiply \(pq^{-1}\) and \(uv^{-1}\), take \(qs=uz\ne0\), so their product is \(ps(vz)^{-1}\).
The identity on products in \(S\) gives additivity on these fractions.

A full matrix over \(S\) gives an injection and has torsion cokernel by clearing right denominators of preimages over \(F_L\).
For a product \(BC\) of two such matrices, the image of \(B\) modulo the image of \(BC\) is the cokernel of \(C\).
Thus the class of the cokernel adds on products.
For an upper triangular full matrix it is the sum of the classes of the diagonal entries' cyclic quotients, by projecting to the last coordinate successively and using injectivity of each diagonal entry.
To triangularize, permute rows and for pivot \(a\ne0\) and nonzero entry \(c\) below it choose \(u,v\ne0\) with \(uc=va\) by the left Ore property.
Multiply that row by \(u\) on the left and subtract \(v\) times the pivot row.
The former operation adds \([S/uS]\) to the cokernel class, while permutations and row additions preserve it.
The same changes hold for \(\partial_L\) of the determinant, since \(\partial_L(-1)=0\).
Induction on the remaining block proves the matrix formula.

To prove surjectivity we show by induction on the rank of \(L\) that all \([M]\) belong to the subgroup generated by these principal cyclic classes.
Rank zero is immediate.
Choose \(\psi\) as above so that \(M\) is finite over \(A\), and take a free \(A\)-submodule \(B\subseteq M\) on lifts of a \(D\)-basis of \(M_\psi\).
Such a basis can be chosen from the images of the generators.
The quotient \(M/B\) is finitely generated torsion over \(A\).
The same holds for \(M/Bt\), since right multiplication by \(t\) is a semilinear bijection for the automorphism \(a\mapsto t^{-1}at\) of \(A\).
Consequently \(M/(B\cap Bt)\), which embeds in their direct sum, is \(A\)-torsion.
Choose a free submodule \(E\subseteq B\cap Bt\) of the same rank as \(B\) by multiplying each basis vector of \(B\) on the right by a nonzero element of \(A\) bringing it into \(Bt\).
The quotient \(M/E\) is again finitely generated torsion over \(A\).

The map \(\delta\) in (7) takes \(E\otimes_A S\) into \(B\otimes_A S\), since \(Et^{-1}\subseteq B\).
These are free submodules of \(I(M)\) by freeness of \(S\) on the left over \(A\).
The restriction is injective and square, hence full by clearing right denominators of a putative kernel vector.
Write \(Q\) for its cokernel, and \(\alpha\) for the map induced by \(\delta\) on the two quotients
\[
           (M/E)\otimes_A S \xrightarrow{\alpha} (M/B)\otimes_A S.
\]
Both terms are finitely generated torsion over \(S\).
We have
\[
                  0\longrightarrow\ker\alpha\longrightarrow Q
                  \longrightarrow M\longrightarrow
                  \operatorname{coker}\alpha\longrightarrow0 .
\]
Indeed a class in \(\ker\alpha\) lifts to \(z\in I(M)\) with \(\delta z\in B\otimes_A S\).
Its image in \(Q\) is the class of \(\delta z\), giving an injection by injectivity of \(\delta\).
These are exactly the classes mapping to zero under \(\epsilon\), and the last cokernel is \(I(M)/(\delta I(M)+B\otimes_A S)\).
It follows that
\[
              [M]=[Q]+[(M/B)\otimes_A S]-[(M/E)\otimes_A S].        \tag{8}
\]
The term \([Q]\) is covered by the matrix formula.
The induction hypothesis applies to the two \(A\)-modules, since \(\ker\psi\) has rank one less.
In detail \(V\mapsto [V\otimes_A S]\) is additive on finitely generated torsion \(A\)-modules, so by part 1 it factors through their multiset group.
It sends \([A/pA]\) to \([S/pS]\).
This proves the induction without assuming a square presentation for \(M\).
Each generator of \(\mathbb Z^{(\mathscr P_L)}\) is realized by a simple representative, proving surjectivity in (1).

### The two weights

Existence and nonnegativity for \(d_\chi\) follow from [C526, (4)](Yin_C_A0526_v1.md#invariance-under-the-ambient-group) on \(H_L\).
The hypotheses there hold as in the first paragraph of this argument.
Part 2 gives uniqueness.
On \(F_L^\times\) the formula follows by taking differences on fractions since least homogeneous terms multiply and \(\ell_{H_L}\) is additive by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).

For a homomorphism \(\eta:L\to\mathbb R\) let \(w_\eta(p)\) denote the width of \(\operatorname{supp}_L p\) in direction \(\eta\).
Write \([M]\) as a finite integral linear combination of \([S/pS]\) by (8), and use the same combination of \(w_\eta(p)\) to define \(W_\eta(M)\).
At a positive multiple of a primitive integral functional \(\psi\) this gives that multiple of \(n_\psi(M)\) by (6).
These directions are dense and each width is continuous as a function of the coordinates of \(\eta\).
Thus the result is independent of the expression, additive and nonnegative for all \(\eta\).
At \(\eta=\chi\) it gives (2) and the extension on fractions by (1).

If \(W_\chi(M)=0\), each support in a chosen expression has unique extreme degrees at \(\chi\) by injectivity.
The same degrees remain extreme in an open neighborhood, so there \(W_\eta(M)=\eta(l)\) for one \(l\in L\).
Vanishing at \(\chi\) gives \(l=0\).
Choose in this neighborhood a positive multiple of a primitive \(\psi\) separating the degrees of the chosen annihilators of generators of \(M\).
Then \(n_\psi(M)=0\) and finite generation over \(A\) gives negligibility by (7).
The reverse implication follows from part 1.

A unitary character \(\lambda:L\to\mathbb T\) acts by multiplying a homogeneous term of degree \(l\) by \(\lambda(l)\).
It preserves \(\ell_{H_L}\), since multiplication of the group basis by \(\lambda\circ\chi\) implements the corresponding trace-preserving automorphism of the regular algebra and intertwines rational operations.
It preserves the degrees and acts on the least term by the same rule.
Conjugation by \(j\in N_G(H)\) preserves \(N\) by [C525](Yin_C_A0525_v1.md#finitely-many-jumps).
The induced order automorphism of \(\Lambda\) is multiplication by \(r_j>0\), since comparing integer multiples determines ratios of elements as in [C526](Yin_C_A0526_v1.md#invariance-under-the-ambient-group).
Conjugation preserves the logarithms between subgroups and carries least terms to least terms, while scaling widths by \(r_j\).
These isomorphisms transport cyclic localizations by the corresponding change of direction, hence preserve negligibility and simplicity.
Their actions on the two weights follow from (2) for cyclic quotients and part 2 for arbitrary modules.

### Induction and localization

For \(L\le L'\), put \(S'=S_{L'}\).
Lifts of the cosets of \(L\) in \(L'\) give a left \(S\)-basis of \(S'\).
Induction is thus exact, takes the given torsion modules to finitely generated torsion modules and sends \(S/pS\) to \(S'/pS'\).
Both weights are preserved by (2) and part 2, using subgroup invariance of the actual logarithms.
The zero test for \(W_\chi\) shows that induction preserves negligible modules.
This also gives preservation of the equivalence by chains of maps.
Applying the induced map on the multiset groups to (1) agrees with \(\partial_{L'}\), first on \(S\setminus\{0\}\) and then on fractions.

Put \(A'=S_{\ker\psi'}\), \(D'=F_{\ker\psi'}\), \(U=T_{\psi'}\), \(M'=M\otimes_S S'\), and take \(t'\) of \(\psi'\)-degree one.
If \(\psi'|_L=0\) then \(S\subseteq D'\), so every inducing generator is killed upon localization by invertibility of its annihilator.
Otherwise write \(\psi'|_L=b\psi\) as in part 4.
Then \(D\subseteq D'\) and \(T=T_\psi\subseteq U\).
Extension to \(U\) factors through \(T\), giving the first formula in (4).
Multiplication gives an isomorphism of left \(T\), right \(D'\) bimodules
\[
                  \bigoplus_{i=0}^{b-1} T\otimes_D D'(t')^i
                         \ \xrightarrow{\ \sim\ }\ U .              \tag{9}
\]
Indeed \(t^kD'(t')^i\) is the whole homogeneous piece of degree \(bk+i\), since \(t\) normalizes \(D'\) and \(t^k(t')^{-bk}\in (D')^\times\).
Distinct pairs \((k,i)\) have distinct degrees.
Each \(D'(t')^i\) has right \(D'\)-dimension one, with left \(D\)-action by inclusion.
Tensoring (9) with \(M_\psi\) now gives the dimension in (4).

### Adjoining free generators

Let \(L'=L\oplus\mathbb Z e\) and choose \(u\in H_{L'}\) of degree \(e\).
For a simple representative \(M\), choose \(\psi\) making it finite over \(A\), and extend \(\psi\) by zero on \(e\).
The resulting primitive \(\psi'\) has the same lift \(t\), and \(A'=S_{\ker\psi'}\) is the skew Laurent ring over \(A\) in \(u\).
The induced module \(M'\) is finite over \(A'\), since its summands as an additive group are the copies \(M u^k\) indexed by \(k\in\mathbb Z\).
By (4) and (9) its localization is
\[
                        X'=X\otimes_D D',\qquad X=M_\psi ,
\]
where \(X\) is a nonzero simple \(T\)-module.
Here \(D'\) embeds in the skew Laurent series \(D((u;\operatorname{Ad}_u))\) by [the cyclic fraction construction in C513](Yin_C_A0513_v1.md#division-by-the-height-variable-after-cancelling-the-constant) applied to \(H_{\ker\psi'}\) with kernel \(H_{\ker\psi}\) and quotient generated by the image of \(u\).
The cyclic degree need not agree with the order on this subgroup.

In a right \(D\)-basis of \(X\), expand vectors of \(X'\) as Laurent series \(\sum_k x_k u^k\) with \(x_k\in X\).
Right multiplication by \(a\in T\) acts at degree \(k\) by
\[
                         x_k\longmapsto x_k(u^k a u^{-k}).          \tag{10}
\]
Indeed \(u\) normalizes \(D\) and sends \(t\) by conjugation into \(Nt\).
For \(a\in D\) the formula is the coefficient law.
For \(a=t^{\pm1}\), move the power of \(t\) to the left of the scalar coordinates in \(D'\).
The induced conjugation acts on their series coefficientwise with the same \(u\)-degrees, since \(t\) normalizes \(D\) and sends \(u\) into \(Nu\) by conjugation.
This series action respects products by the monomial laws and the finite sums at each degree, and agrees on fractions by uniqueness of inverses.
In particular the contribution from \(x_k u^k\) is
\[
                  (x_k a)(a^{-1}u^k a u^{-k})u^k
                        = \big(x_k(u^k a u^{-k})\big)u^k ,
\]
where \(a^{-1}u^k a u^{-k}\in N\subset D^\times\).
This proves (10).

For a nonzero \(U\)-submodule \(V\subseteq X'\), take the degree-zero coefficients of all its vectors with no negative terms.
They form a \(T\)-submodule of \(X\) by (10).
It is nonzero by shifting a nonzero vector on the right by a power of \(u\), so it equals \(X\).
Lift a basis of \(X\) to such vectors of \(V\).
They are right linearly independent over \(D'\), since in any nontrivial relation we can shift all scalar coefficients on the right to make their minimum degree zero and obtain a nontrivial relation on the constant terms.
Their number is \(\dim_{D'} X'\), so \(V=X'\).
As \(M'\) is finite over \(A'\), detection by \(\psi'\) proves simplicity modulo negligible modules.
Iterating handles any finite rank direct summand.

Suppose two simple representatives \(M,B\) induce the same simple class upon adjoining \(e\).
Choose \(\psi\) for both, and take \(X=M_\psi\), \(Y=B_\psi\).
Their two extended simple modules are isomorphic by localization.
Restrict such a \(U\)-isomorphism to \(X\subset X'\) and take a coefficient of the image in \(Y\otimes_D D'\) at a degree \(k\) where the resulting map is nonzero.
By (10) this gives a nonzero \(T\)-map
\[
                       X\longrightarrow (\operatorname{Ad}_{u^{-k}})_* Y .
\]
It is an isomorphism by simplicity.
Conjugation by \(u^{-k}\) preserves the direction \(\psi\), so the graph argument identifies \(M\) with the corresponding conjugate of \(B\) modulo negligible modules.
This proves the necessary implication in (5) for one free generator.

### Finite index enlargement

Suppose \(C=L'/L\) is finite and \(M\) represents a class in \(\mathscr P_L\).
Extend a primitive \(\psi\) rationally to \(L'\), clear denominators and divide by the positive generator of the image to obtain \(\psi'\) with restriction \(b\psi\) as in (4).
We first describe the localized rings for **every** such pair of directions.
For lifts \(u_c\in H_{L'}\) of the cosets \(c\in C\), with \(u_0=1\), one has
\[
                     U=\bigoplus_{c\in C}T u_c .                   \tag{11}
\]
Indeed \(\ker\psi\) has finite index in \(\ker\psi'\).
The sum of \(D\)-multiples of lifts of the cosets of these kernels is direct by clearing left denominators over \(A\) and using the direct degree decomposition.
It is a subring of \(D'\), since the lifts normalize \(D\) and products of lifts differ from the selected lifts by elements of \(H_{\ker\psi}\).
It is a division ring by finite left dimension over \(D\), since right multiplication by a nonzero member is injective and hence surjective.
It contains \(S_{\ker\psi'}\), so it is \(D'\).
Now (9) gives (11) by using these kernel representatives times \((t')^i\), \(0\le i<b\).
They represent all cosets exactly once, by first comparing \(\psi'\)-degrees modulo \(b\).
Changing to any other lifts preserves (11).
Each \(u_c\) normalizes \(T\), and the section factors belong to \(H_L\subseteq T^\times\).

For \(X=M_\psi\) simple and nonzero write \(Z=X\otimes_T U\).
It has finite length by (4).
On restriction to \(T\) it is a direct sum of the simple modules \((\operatorname{Ad}_{u_c^{-1}})_*X\) by (11).
Take a simple \(U\)-quotient \(Y\) and let \(f:Z\to Y\) be the quotient map.
Its restriction \(g\) to \(X\otimes 1\) is nonzero since this copy generates \(Z\), and is injective by simplicity.
For each character \(\lambda:C\to\mathbb T\) use the automorphism \(\beta_\lambda\) of \(U\) multiplying the \(c\)-component by \(\lambda(c)\).
It agrees with the extension of the degree twist on \(S'\) because it fixes \(T\) and has the specified action on the lifts.
The maps
\[
            Z\longrightarrow (\beta_\lambda)_* Y,\qquad
            x\otimes w\longmapsto g(x)\beta_\lambda^{-1}(w)
                                                                     \tag{12}
\]
are balanced and \(U\)-linear for the displayed transported action.
Together they are injective.
For \(\sum_c x_c\otimes u_c\) in their common kernel, multiply the equation for each \(\lambda\) by \(\lambda(c_0)\) and sum over all characters.
For \(c\ne c_0\) the coefficient sum vanishes by multiplying the set of characters by one distinguishing \(c\) and \(c_0\).
Such characters exist by the [cyclic decomposition of finite abelian groups](../literature/pdf/Hun74.pdf#page=102).
The remaining positive integer multiple of \(g(x_{c_0})u_{c_0}\) vanishes, forcing \(x_{c_0}=0\) in characteristic zero.

Thus \(Z\) is a submodule of a finite direct sum of the simple twists in (12).
For completeness, in this ambient sum adjoin to \(Z\) as many of the coordinate summands as possible while keeping their sum with \(Z\) direct.
Each remaining simple coordinate meets this enlarged sum nontrivially and so lies in it.
Projection modulo the adjoined coordinates identifies \(Z\) with a direct sum of the remaining coordinates.
All its simple factors are therefore twists of \(Y\).
Conversely \((\beta_\lambda)_* Z\simeq Z\) by the map \(x\otimes w\mapsto x\otimes\beta_\lambda(w)\) from the twist to the original module.
It follows that the orbit is full and every class in it occurs with equal multiplicity.

Choose now \(\psi\) making \(M\) finite over \(A\).
Then \(M'\) is finite over \(A'\), since it is already finite over \(A\) by the finite coset decomposition of \(S'\) and normalization of \(A\) by the lifts.
The module \(Z=M'_{\psi'}\) is nonzero.
For a direct sum decomposition of \(Z\) into simples, take in \(M'\) the preimages of its summands.
Each preimage is simple modulo negligible modules by detection at \(\psi'\).
The map from their external direct sum to \(M'\) given by addition has negligible kernel and cokernel, since it localizes to an isomorphism and all modules involved are finite over \(A'\).
Transport by each character commutes with localization, and the graph test identifies any two classes with isomorphic surviving simples.
This proves the asserted direct sum and orbit conclusions upstairs.

If two simple classes acquire a common factor, choose \(\psi\) making both representatives finite over \(A\).
The common factor survives at \(\psi'\) by the same finiteness argument, and its localization embeds into both induced modules by the proven semisimplicity.
On restriction to \(T\) take any simple submodule of that localization, which exists by finite length from (11).
Projection into a nonzero component of each induced module identifies it with a conjugate of each original localized simple by (11).
The two original classes are conjugate by an element of \(H_{L'}\), by composing the conjugations and using the graph test.
This proves the necessary direction of (5) in the finite index case.

### Common factors

Every enlargement factors as \(L\le L_1\le L'\), where \(L_1=L\oplus B\) and \(L'/L_1\) is finite.
Indeed lift generators of the free part of \(L'/L\) in its [cyclic decomposition](../literature/pdf/Hun74.pdf#page=102) to generate \(B\).
Induction is transitive by multiplication on the tensor factors, so the two preceding cases give the direct sum assertion and transitivity of the finite order character action using characters of \(L'/L_1\).
Every character of \(L'/L\) acts on the induced module by the same change of variables as for \(Z\), so allowing all finite order characters leaves the orbit unchanged.
All summands have equal weights under these twists.
Their totals are the original weights by induction, so the ratio of each is the original ratio (3), including when the numerator is zero.
This conclusion iterates along any further enlargements.
At any direction \(\psi'\) the twists extend to automorphisms of \(T_{\psi'}\), so either all or none of the summands survive.
Formula (4) decides which occurs for nonzero restriction.

For (5), conjugation by any \(h\in H_{L'}\) preserves every intermediate lattice ring, since \(H/N\) is abelian.
It commutes with induction up to the isomorphism given by applying the same conjugation to the ring tensor factor.
Hence the necessary direction composes along successive enlargements.
Indeed a common factor in the final lattice gives conjugate intermediate simple factors by the last step, and transporting one original class by this conjugation gives a common intermediate factor.
Applying the preceding step and composing the conjugations proves necessity.
Conversely an inner automorphism on \(S'\) induces the identity on module classes, explicitly by \(m\mapsto mh^{-1}\) from the transported module to the original one for \(\operatorname{Ad}_h\).
This gives equality of the induced multisets and proves (5).

### Source checks

On 14 December 2026 UTC we checked and accept [Hungerford, Theorem II.2.1, p. 76](../literature/pdf/Hun74.pdf#page=102) in the local Springer edition for the structure of the finitely generated abelian groups above.
We checked the statement without a separate audit of its proof.
For attribution we checked [II.8.9–11, pp. 109–111](../literature/pdf/Hun74.pdf#page=135) for refinement of group series and [IX.1.10, p. 419](../literature/pdf/Hun74.pdf#page=445) for maps between simple modules.
The former calculation was given directly on submodules, and in the latter a nonzero map between simples has zero kernel and full image by their definitions.
The right module convention is obtained by passing to the opposite ring.

A bounded search that day concerned critical modules over crossed products of division rings by free abelian groups, induction of such modules and widths in multivariable skew Laurent rings.
The local [Jaikin-Zapirain, Theorem 2.1, p. 116](../literature/pdf/JZ99.pdf#page=3) assumes simplicity of the crossed product for a generation result, which is not assumed here.
Search leads on the Brookes–Groves invariant and noncommutative Alexander norms concerned related dimension or width questions.
No external classification or norm result from these leads is used.
The direct module argument settles the required comparison without a priority claim.

## Current assessment

[Selected decision](#decision-reviewed-degree-factors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T02:53 |
| status | open |
| reason | The proposed proof of the additive classification, the width test and the behavior of all factors and their multiplicities under induction awaits review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Parts 1–5 for all finitely generated degree lattices in one convex jump, including (1)–(5). |
| argument | [Argument](#argument) | Detection by one cyclic localization, (7)–(8) on induced modules, real widths, changes of lattice, character twists and descent of common factors. |
| dependency | [C525](Yin_C_A0525_v1.md#finitely-many-jumps) | Normality of the lower subgroup and the ordered real embedding of the quotient. |
| dependency | [C526](Yin_C_A0526_v1.md#argument) | Noetherian Ore domains, exact cyclic localization, the skew Laurent principal ideal property, positive dilations and the nonnegative weight in (4) there, applied inside each preimage of a finite degree lattice. |
| dependency | [C517](Yin_C_A0517_v1.md#statement) | Ordered and actual division rings, local indicability and the Dieudonné determinant. |
| dependency | [C513](Yin_C_A0513_v1.md#argument) | Subgroup invariance and multiplication of finite logarithms, and the cyclic Laurent expansion for the generator of a new direct summand. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 on the structure of finitely generated abelian groups for lattice coordinates, splitting the enlargement and separating cosets by characters. |
| support | [Hun74, group series](../literature/pdf/Hun74.pdf#page=135) | II.8.9–11 for attribution of the refinement argument. |
| support | [Hun74, simple modules](../literature/pdf/Hun74.pdf#page=445) | IX.1.10 for attribution of the nonzero map argument between simple modules. |
| support | [C528](Yin_C_A0528_v1.md#factoring-over-finite-sets-of-degrees) | The abelian factor comparison motivating (3) and (5). |

### Decision reviewed-degree-factors

| Field | Value |
| --- | --- |
| date | 2026-12-14T03:19 |
| status | proved |
| reason | A common separating direction detects all subquotients of a finite list. The induced exact sequence reduces additive functions to principal values. Laurent coefficients control pure extensions and finite character twists control finite-index induction, including multiplicity and merging. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Parts 1–5 for all finitely generated degree lattices in one convex jump, including (1)–(5). |
| argument | [Argument](#argument) | Detection by one cyclic localization, (7)–(8) on induced modules, real widths, changes of lattice, character twists and descent of common factors. |
| dependency | [C525](Yin_C_A0525_v1.md#finitely-many-jumps) | Normality of the lower subgroup and the ordered real embedding of the quotient. |
| dependency | [C526](Yin_C_A0526_v1.md#argument) | Noetherian Ore domains, exact cyclic localization, the skew Laurent principal ideal property, positive dilations and the nonnegative weight in (4) there, applied inside each preimage of a finite degree lattice. |
| dependency | [C517](Yin_C_A0517_v1.md#statement) | Ordered and actual division rings, local indicability and the Dieudonné determinant. |
| dependency | [C513](Yin_C_A0513_v1.md#argument) | Subgroup invariance and multiplication of finite logarithms, and the cyclic Laurent expansion for the generator of a new direct summand. |
| dependency | [Hun74](../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1 on the structure of finitely generated abelian groups for lattice coordinates, splitting the enlargement and separating cosets by characters. |
| support | [Hun74, group series](../literature/pdf/Hun74.pdf#page=135) | II.8.9–11 for attribution of the refinement argument. |
| support | [Hun74, simple modules](../literature/pdf/Hun74.pdf#page=445) | IX.1.10 for attribution of the nonzero map argument between simple modules. |
| support | [C528](Yin_C_A0528_v1.md#factoring-over-finite-sets-of-degrees) | The abelian factor comparison motivating (3) and (5). |
| review | [Independent finding R493](../audits/reviews/Yin_R_A0493_v1.md#finding) | All five parts including localization at any primitive direction, weights, induction and the common factor criterion. |
| support | [Hun74 on splitting](../literature/pdf/Hun74.pdf#page=463) | IX.3.6 on pp. 437–438 for the coordinate complement construction after (12). |
