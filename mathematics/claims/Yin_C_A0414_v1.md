---
author: Yin
---

# A fixed word problem for the torsion-free Atiyah conjecture

We construct a two-generator group before deciding the conjecture.
It contains a representative of every nonempty effectively closed class of finitely marked torsion-free groups.
Inside its rational-coefficient division closure we specify a three-generator group of unitaries.
The subgroup's word problem is decidable if integrality holds and computes the jump of the ambient word problem if integrality fails.

## Statement

Write \(\mathsf A\) for the [complex strong Atiyah assertion](../tasks/Yin_T_A0001_v1.md#contract) and \(\mathsf K\) for the [complex zero-divisor assertion](../tasks/Yin_T_A0002_v1.md#contract), each over all torsion-free discrete groups.
Use the left regular representation, group trace \(\tau\), unnormalized matrix trace \(\operatorname{Tr}\) and kernel dimension \(\nu\).
Write \(D_{\mathbb Q}(G)\) for the [division closure](../audits/literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra) of \(\mathbb QG\) in \(L^0(\mathcal N(G))\).
Every inverse in a rational expression must exist in this affiliated algebra.

For a marked group \(G\), let \(B_G\) be the set of words equal to the identity, using integer labels for a countable marking.
For an oracle \(B\) put \(B'=\{k:\Phi_k^B(k)\text{ halts}\}\), with \(\Phi_k\) an effective numbering of oracle programs.
The notation \(0'\) denotes the ordinary halting set and \(0''\) its jump.
An oracle \(B\) is low if \(B'\equiv_T0'\).
An effectively closed class of markings of a fixed finite length is given by enumerating forbidden finite patterns of word equalities and inequalities.

### Two choices of word problem

There are a low oracle \(B_\circ\) and a torsion-free group \(H_*=\langle b,t\rangle\) with \(B_{H_*}\equiv_T0'\), both chosen independently of the truth of \(\mathsf A\) and \(\mathsf K\), with the following properties.

1. Every nonempty effectively closed class of finitely marked torsion-free groups has a representative in \(H_*\) whose marked word problem is computable in \(B_\circ\).
   The oracle \(B_\circ\) can select a marking uniformly on the promise of nonemptiness.
   There is a nonempty effectively closed class with no computably enumerable word problem.
2. Each of \(\mathsf A\) and \(\mathsf K\) is equivalent to its assertion on \(H_*\) alone.
   Each is also equivalent to its assertion on all two-generator torsion-free groups with word problem Turing equivalent to \(B_\circ\).
   For the latter test the group may vary.
   In the case of \(\mathsf A\) it suffices in either test to exclude positive integral matrices of nullity in \([1/2,65/128]\).

### A fixed group of rational unitaries

There are fixed words \(s,y,z,d\) in \(b,t\), with \(d\) central of infinite order, and a computable list of expressions \(U_e\) over \(\mathbb QH_*\).
Each expression is defined and gives a unitary commuting with \(s\).
Write
\[
  Y_e=U_e y U_e^*,\qquad C_k(Y)=[s^kYs^{-k},z],\qquad
  \pi_{e,k}=(C_k(Y_e)-1)(d-1)^{-1},\qquad k\in\mathbb Z,
\]
where \([a,b]=aba^{-1}b^{-1}\).
We have \(C_k(y)=1\) and each \(\pi_{e,k}\) is an orthogonal projection.
For every \(e\),
\[
                  (C_{-1}(Y_e)-1)(C_{-2}(Y_e)-1)=0.              \tag{1}
\]
At most one \(U_e\) differs from the identity.
Thus the partial products \(V_N=U_0\cdots U_N\) are eventually constant, with at most one change.
Write \(V\) for the eventual value, \(Y=VyV^*\) and
\[
                            \Gamma_*=\langle s,Y,z\rangle .
\]
This prescription fixes a three-generator torsion-free solvable subgroup of derived length at most three.
It specifies an element \(V\) of the division closure by a stabilizing sequence, without giving a computable stopping rule or a single advance choice of a finite expression for \(V\).

If \(\mathsf A\) holds then every \(U_e=1\) and \(B_{\Gamma_*}\) is decidable.
If \(\mathsf A\) fails then \(B_{\Gamma_*}\equiv_T0''\).
In this case there is one \(e\) for which both factors in (1) are nonzero and, for all \(k\ge0\),
\[
        4\tau(\pi_{e,k})=
        \begin{cases}
           2^{-n} &\text{if }\Phi_k^{0'}(k)\text{ first halts at step }n\ge1,\\
           0 &\text{if it never halts}.
        \end{cases}                                             \tag{2}
\]
For this index \(Y=Y_e\).

In fact one can prescribe an abstract marked group \(\Delta=\langle\sigma,\eta,\zeta\rangle\) of this degree in advance.
Failure of \(\mathsf A\) is equivalent to the existence of a faithful representation of \(\Delta\) by unitaries in \(D_{\mathbb Q}(H_*)\) satisfying the single ring relation (1), with the images of \(\sigma,\eta,\zeta\) in place of \(s,Y_e,z\).
When such a representation exists the prescribed triple \(s,Y,z\) gives one.
The relation is imposed on the representation in the ring.

### Ordered sequences

Under failure of \(\mathsf A\), the [ordered sequence theorem](Yin_C_A0395_v1.md#the-sequence-and-the-oracle) holds with its seed \(H\) equal to \(H_*\).
In particular one can fix the rational expression, the words and the integral matrix template of that theorem so that for **every** \(X\ge_T0'\) the sequences in \([0,1]\) realized there with ambient word problem of degree \(X\) are exactly the uniformly \(X\)-computable ones.
Here computability means approximation to within \(2^{-N}\) on input \(k,N\).
The two-generator ambient group for an ordered sequence may depend on the sequence and the oracle.
Only (1)–(2) and the preceding single-group tests require the one ambient group \(H_*\).

## Argument

### Choosing a single low oracle

Encode a \(d\)-marking by the bits of a normal subgroup of the free group on \(d\) letters, in a computable order of the reduced words.
Failure of any of the subgroup or normality axioms is witnessed by finitely many bits.
The same is true for failure of torsion-freeness of the quotient, by a word \(w\ne1\) there with \(w^m=1\) for some \(m\ge2\).
Consequently we can list all the classes in the statement, allowing the marking length to vary between classes, by adjoining arbitrary computable enumerations of further forbidden patterns.

For any such closed class \(P\), emptiness inside a cylinder is computably enumerable, uniformly in the description and cylinder.
Indeed discard prefixes violating any forbidden pattern seen so far, testing at length \(n\) only the first \(n\) stages and patterns within that length.
The surviving strings form a computable binary tree with exactly the required paths.
An empty level is a finite certificate, and a tree with nodes at arbitrarily large levels has a path by taking a child of unbounded remaining height at each step.
The same reasoning applies to any effectively closed subset of binary sequence space.

Here is the low basis argument for a nonempty \(P\).
Starting with \(P\), at stage \(i\) ask \(0'\) whether the current class intersected with
\[
                        \{B:\Phi_i^B(i)\text{ diverges}\}
\]
is empty.
This is again an effectively closed condition, since a halting computation uses finitely many bits.
Keep the intersection when nonempty and otherwise keep the current class.
Then fix bit \(i\) to zero if possible and to one otherwise, using the same emptiness test.
Each stage produces an ordinary finite description of the next effectively closed class, with the finitely many previous choices inserted as constants.
The resulting sequence belongs to all retained classes by closedness.
The first choice at stage \(i\) computes its \(i\)-th jump bit using \(0'\), and oracle programs ignoring their oracle give the reverse reduction.

We use this argument just once.
On a four-marking \(u,y,z,d\) require torsion-freeness, \(d\ne1\), and for all \(n\ge0\)
\[
                 [u^n y u^{-n},z]=d^{f(n)},\qquad f(n)\in\{0,1\}.
\]
Whenever the ordinary program \(\Phi_n(n)\) halts with a binary output, forbid that output for \(f(n)\).
These conditions are effectively closed.
They are consistent since one can choose opposite bits where specified and then use the [group \(L_\Lambda\), equations (3)–(4)](Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths), with \(\Lambda=\{n:f(n)=1\}\).
In that construction the commutator is given by the difference of the two array positions and the central letter has infinite order.

No member has computably enumerable word problem.
Such an enumeration, run until one of the two possible equalities appears, would compute \(f\), contrary to its value at an index of this very algorithm.
Fix a low member \(G_\circ\) by the preceding construction and put \(B_\circ=B_{G_\circ}\).
In particular \(B_\circ\le_T B_\circ'\equiv_T0'\), since a program can halt precisely on a positive answer to a single oracle query.

The bits \(f\) read from \(B_\circ\) select a point of any nonempty \(P\) uniformly.
At a prefix with an extension in \(P\), form the index of a program ignoring its input and reporting the first child certified to have no extension.
Use the value of \(f\) at this index as the next bit.
If one child is impossible the other is selected, and if both are possible either bit works.
This proves the assertion even though the procedure gives no decision of nonemptiness.

Let \(G_i\) be the marking so selected in class \(i\) when nonempty and the trivial marking of the requested length otherwise.
This whole family has word problem uniformly computable in \(0'\), because \(0'\) can decide the initial emptiness question.
Every individual \(B_{G_i}\) is computable in \(B_\circ\).

### The spectral tests

Enumerate triples \(e\) consisting of a marking length, a square integral group-ring matrix \(A_e\) in these free letters and a positive integer \(j\).
Choose an integer \(M>\|A_e\|^2\) uniformly over all quotients, for instance one plus the square of the sum of absolute coefficients in all entries.
For a marking \(G\) write
\[
  h_n(G)=(\operatorname{Tr}\otimes\tau_G)
                 \big((I-M^{-1}A_e^* A_e)^n\big).
\]
Spectral calculus gives \(h_n(G)\downarrow \nu_G(A_e)\), and a finite expansion computes \(h_n\) as a rational number from finitely many word tests.
Call \(e\) successful if there is a torsion-free marking satisfying
\[
       h_j(G)\le65/128,\qquad h_n(G)\ge1/2\quad(n\ge1).           \tag{3}
\]
These conditions define an effectively closed class with computable index \(i(e)\).
Write \(K_e=G_{i(e)}\).

By the [range theorem](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities), failure of \(\mathsf A\), even at a complex matrix of irrational nullity, gives a positive integral square matrix of nullity \(1/2\) in some finitely generated torsion-free group.
Its moments eventually fall below \(65/128\).
Conversely success in (3) gives a noninteger nullity in \(K_e\), unchanged on replacing \(A_e\) by \(A_e^* A_e\).
Thus failure is equivalent to the existence of a successful \(e\).

For \(\mathsf K\), retain the distinct elements in the two finite supports of a counterexample and the full equality pattern among their pairwise products, marking the subgroup by the supports.
These are finitely many word tests.
Every realization preserves the two nonzero elements and the vanishing product with exactly the original complex coefficients.
No algorithm for those coefficients is needed.

Both arguments give counterexamples, when they exist, in individual \(G_i\).
Inclusions of groups preserve nonzero finite sums, traces, kernel dimensions and actual affiliated inverses by [replication on right cosets](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
We will include all \(G_i\) in \(H_*\).
For the low-degree assertion it will instead suffice to embed \(G_i\times G_\circ\) into a two-generator group preserving its word problem degree.

### A computable list of expressions for projections

Call \(e\) selected if it is successful and every smaller index is unsuccessful.
For a given \(e\) this condition is decidable in \(0'\) by finitely many emptiness tests.
It selects at most one index and does not require deciding whether any successful index exists.

We construct finitely generated torsion-free marked groups \(F_e\) with word problems uniformly computable in \(0'\) and projections \(p_e\in D_{\mathbb Q}(F_e)\) satisfying
\[
           \tau(p_e)=
           \begin{cases}
                1/2 &\text{if }e\text{ is selected},\\
                0 &\text{otherwise}.
           \end{cases}                                         \tag{4}
\]
Only the groups require the oracle.
The expressions in the marked letters are produced from \(e\) by an ordinary algorithm, including at unselected indices.

Use \(K_e\) for a selected index and a trivial marking of the same length for every unselected index.
Take the direct product with \(\langle c\rangle\), with \(c=1\) in the selected case and a fresh infinite cyclic generator otherwise.
Put \(T=A_e+(c-1)I\).
For an unselected index Fourier transformation in \(c\) gives a matrix polynomial with monic determinant.
It is invertible almost everywhere and \(\nu(T)=0\).
In the selected case \(\alpha=\nu(T)\) lies in \([1/2,65/128]\).
It is then uniformly computable in \(0'\).
Indeed \(\alpha<q\) for rational \(q\) is equivalent to \(h_n(K_e)<q\) for some \(n\), a search relative to the **fixed** \(B_\circ\) using the selector on this nonempty class.
The jump \(B_\circ'\) decides the search, so bisection gives the required precision.
Using just the uniform \(0'\) algorithm for all marked groups followed by its jump would give a weaker bound.

For an \(h\)-column bounded rational matrix \(T\) of nullity at most one, the [free row formula (9)](Yin_C_A0248_v2.md#removing-one-dimension-and-passing-to-a-scalar) gives the positive contraction
\[
              x=1-R(T^*T+R^*R)^{-1}R^*,\qquad
              R=(1,w,\ldots,w^{h-1})
\]
with \(\nu(x)=\nu(T)\) after adjoining a free cyclic generator \(w\).
The inverse exists, and the Gram elimination there uses scalar inverse gates in a fixed order.
Apply this formula to the preceding \(T\) and denote the resulting group by \(M_e\).

In \(M_e\wr\mathbb Z\) sum six copies of \(x\) on distinct lamps to obtain \(S\).
The six kernels are independent and their intersection is the kernel of \(S\), of trace \(\delta=\nu(T)^6\).
Put \(\beta=1-\delta\).
In the selected case,
\[
           28\delta\le28(65/128)^6<1/2<35/64\le35\delta.
\]
We choose a set of lengths \(I_e\subseteq\mathbb N_0\) computably in \(0'\) so that
\[
                   4\delta+\delta^2\sum_{\ell\in I_e}\beta^\ell
                             =1/14.                             \tag{5}
\]
Start with \(r_0=(1/14-4\delta)/\delta\in(0,1)\).
Approximate \(r_\ell\) within \(1/8\), set \(\epsilon_\ell=0\) if the approximation is below \(1/2\) and \(\epsilon_\ell=1\) otherwise, and put
\[
                     r_{\ell+1}=(r_\ell-\epsilon_\ell\delta)/\beta .
\]
For \(\epsilon_\ell=0\) we have \(r_\ell\le5/8<\beta\), and for \(\epsilon_\ell=1\) we have \(r_\ell\ge3/8>\delta\).
Hence all remainders stay in \([0,1]\).
Every finite step can be computed to the indicated precision from \(\delta\) and previous choices, since \(\delta\ge1/64\) and \(\beta>3/4\).
Iterating and letting the tail \(\beta^N r_N\) tend to zero proves (5) with \(I_e=\{\ell:\epsilon_\ell=1\}\).
Fix a deterministic approximation algorithm throughout.
No test of equality between computable reals enters the choices.

Use \(\Lambda_e=\mathbb N_0\setminus I_e\) in the selected case and \(\Lambda_e=\varnothing\) otherwise.
Over
\[
                  ((M_e\wr\mathbb Z)\wr\mathbb Z)\times L_{\Lambda_e}
\]
take the [eight-coordinate matrix \(X\) in (5) of the range proof](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions), with \(S\) as weight, \(a_0=0\) and \(b_0=1\).
All wreath products are restricted.
In the selected case the hypotheses of that calculation hold since \(S\) is bounded and positive, \(0<\delta<1\), and the second wreath product supplies independent copies of its whole spectral law.
Its formula (6) gives \(\nu(X)=1/14\) by (5) above.

For an unselected index the finite-interval calculation would be inapplicable because \(\delta=0\).
Instead \(S\) is injective.
With \(t_0\) the outer shift and \(v\) the shift in \(L_{\Lambda_e}\), the first four equations are \(S_0(t_0^{-1}-v)\xi=0\) for the four primary coordinates, where \(S_0\) is the origin copy.
Since \(t_0 v\) has infinite order, \(1-t_0 v\) is injective, so these coordinates vanish.
The other equations then kill both auxiliary columns by injectivity of \(S_0\) and of \(t_0S_0t_0^{-1}\).
Thus \(\nu(X)=0\) in this case.

Apply the free row formula again, now to seven diagonal copies of \(X\).
The resulting positive contraction \(a\) over a group \(N_e\) has nullity \(1/2\) in the selected case and zero otherwise.
In a second copy \(N_e'\) take the corresponding \(a'\), and set
\[
       F_e=N_e*(N_e'\times\langle g\rangle),\qquad
       b_0'=(g-1)^*a'(g-1),\qquad
       p_e=1-a(a^2+b_0')^{-1}a .
\]
Here \(g\) is infinite cyclic in the selected case and trivial otherwise.
In the selected case \(g-1\) is an affiliated unit, so \(b_0'\) has rank \(1/2\).
The [complementary-rank formula (10)](Yin_C_A0248_v2.md#exact-projections-and-matrix-units) applies to these bounded positive elements in separate free factors and gives the kernel projection of \(a\).
Otherwise \(b_0'=0\) and \(a\) is an affiliated unit, so the expression is defined and equals zero.
This proves (4).

The markings always include \(c,g\), even when their values are trivial.
The matrix for the interval equations uses just the named generators of \(L_{\Lambda_e}\), independently of the membership algorithm for \(\Lambda_e\).
All the formulas, including scalar elimination of the matrix inverses, are therefore computable syntactically.
The group word problems are uniformly decidable with \(0'\) by the finite array law of \(L_{\Lambda_e}\), free product reduction, coordinatewise products and finite lamp normal forms.
Torsion-freeness follows from the same constructions, using the projection to the shift at each wreath step.

### The common ambient group

Set
\[
           H_0=\bigoplus_i G_i\ \oplus\ \bigoplus_e F_e,\qquad
           W=H_0\wr\mathbb Z .
\]
These restricted direct sums have a computable list of marked letters and word problem computable in \(0'\).
To compute the latter one need only process the finitely many indicated components.
The same is true of \(W\).

Use the [two-dimensional array group \(L_{2,A}\)](Yin_C_A0395_v1.md#encoding-by-a-single-conjugation) with first and second translations \(u,s\), origin generators \(y,z\) and central letter \(d\) of infinite order.
Choose \(A\subseteq\mathbb Z^2\) by taking exactly
\[
 \begin{split}
       &(1,-1),\ (2,-2),\\
       &(-1,k) \quad (k\in0'),\\
       &(n,k) \quad (k\ge0,\ \Phi_k^{0'}(k)\text{ first halts at step }n\ge1).
 \end{split}                                                    \tag{6}
\]
The bounded simulation decides membership in \(A\) relative to \(0'\).
The commutator rule is
\[
             [s^k u^i y u^{-i}s^{-k},z]=d^{\mathbf1_A(i,k)}.     \tag{7}
\]
In particular \(C_k(y)=1\) for all integers \(k\).
The array law and (7) at \(i=-1\) imply \(B_{W\times L_{2,A}}\equiv_T0'\).
The quotient by \(Z=\langle d\rangle\) has word problem computable in \(0'\), since the quotient array law omits the central term.

We give the countable version of the [two-generator construction preserving \(d\)](Yin_C_A0395_v1.md#two-generators-preserving-the-central-element-and-the-word-problem-degree).
Suppose \(J\) is torsion-free with numbered generators \(h_i\), \(i\ge1\), and \(Z\) is a central infinite cyclic subgroup with a specified generator, or \(Z=1\).
Assume an oracle decides both word problems of \(J\) and \(J/Z\).
Use the base \(J*_Z(Z\times F(a,b))\) and match the lists
\[
       f_i=a^{-i}ba^i\quad(i\ge0),\qquad
       g_0=a,\quad g_i=h_i b^{-i}ab^i\quad(i\ge1)
\]
by an HNN letter \(t\) with \(t^{-1}f_i t=g_i\) fixing \(Z\) by conjugation.
Both lists freely generate modulo \(Z\).
Indeed projection to \(F(a,b)\) kills \(J\), and a reduced product in the first list, collecting consecutive equal indices, has nonzero intervening powers of \(a\) between powers of \(b\).
For the second list exchange the letters.
This defines an isomorphism between the products of \(Z\) with the two free subgroups.

The [normal forms](Yin_C_A0377_v3.md#normal-form-source) give embeddings, and torsion-freeness follows since any finite cyclic group acting without inversions on the [corresponding tree](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) fixes a vertex, by taking the center of the hull of a finite orbit.
The two generators \(b,t\) recover \(a=t^{-1}bt\) and \(h_i=t^{-1}f_i t b^{-i}a^{-1}b^i\) by computable words.
The central subgroup stays central.

For clarity, the unbounded indices do not affect the word algorithm.
The quotient test in \(J/Z\) decides membership in \(Z\) in \(J\), and searching signed powers gives the exponent when needed.
This yields amalgam reduction and the same membership test with exponents in the base.
Project a candidate HNN subgroup word to \(F(a,b)\).
For the first subgroup require total \(a\)-exponent zero and nonpositive prefix \(a\)-exponent at every run of \(b\).
Its negative at a run is precisely the required index \(i\), so multiplying the recovered powers of \(f_i\) reconstructs the projected word.
Exchange letters for the second subgroup and lift using the corresponding \(g_i\).
In both cases test whether the discrepancy from the lift belongs to \(Z\).
These operations decide and rewrite both types of Britton pinch.
After removing pinches a reduced word with a stable letter is nontrivial, and the base case is decidable with the given oracle.

Take \(J=W\times L_{2,A}\) and \(Z=\langle d\rangle\) to obtain \(H_*\).
Take \(J=G_i\times G_\circ\) and \(Z=1\) for the other assertion, padding the marking by identity letters.
The explicit embeddings give both reverse degree inequalities.
This proves the two word problem reductions, with no requirement of a recursive presentation.

### The commutators and the abstract group

At the lamp sites of \(W\) put \(P_j=S^{-j}p_e S^j\), with \(p_e\) at the origin and \(S\) now the shift of \(W\).
Here \(e\) is fixed and \(j\) denotes a site.
Put \(q_j=1-P_j\), \(E=q_{-1}P_0\) and for \(v=1,u\) define
\[
           B_v=S(P_0 v+q_0),\qquad
           Z_v=E B_v(1-(1-E)B_v)^{-1}E,\qquad
           U_e=1-E+Z_1^* Z_u .                                  \tag{8}
\]
For the selected index these are precisely the [weighted motions in (8) of the conjugation proof](Yin_C_A0395_v1.md#a-rational-unitary-from-one-projection), applied inside \((F_e\wr\mathbb Z)\times\langle u\rangle\).
The trace \(1/2\) in (4) supplies the required independent fair bits.
For every unselected index \(E=0\) and both pivots are \(1-S\), an affiliated unit, so \(U_e=1\).
Thus (8) always gives a defined rational unitary commuting with \(s\).
The computable words in the embedding prove the asserted computability of the list.

More explicitly \(U_e=\sum_{i\ge0}R_{e,i}u^i\), with an orthogonal partition of the identity by projections in \(\mathcal N(W)\).
For the selected index these are \(1-E\) at zero and the events \(01^i0\) starting at site \(-1\) for \(i\ge1\).
Their traces are \(3/4\) and \(2^{-i-2}\), respectively.
Otherwise \(R_{e,0}=1\).
The [conjugation calculation](Yin_C_A0395_v1.md#encoding-by-a-single-conjugation) now gives
\[
           Y_e=\sum_{i\ge0}R_{e,i}u^i y u^{-i},\qquad
           \pi_{e,k}=\sum_{i\ge0}\mathbf1_A(i,k)R_{e,i}.
\]
Indeed the projections commute with the second factor, so on each summand the commutator is given by (7).
Multiplication by \(d-1\) is injective by the infinite order of \(d\).
The sums converge strongly.
In particular \(\pi_{e,-1}=R_{e,1}\) and \(\pi_{e,-2}=R_{e,2}\).
This gives (1), with both factors nonzero exactly for the selected index if one exists.
Thus at most one \(U_e\) can differ from one, proving the asserted stabilization of \(V_N\).
Formula (2) follows from (6) at the selected index.

On each nonzero piece \(R_{e,i}\) the second factor acts faithfully because the ambient representation before embedding is the tensor product of the two regular representations.
Thus \(\langle s,Y_e,z\rangle\) embeds in the product of the corresponding copies of \(L_{2,A}\).
The array base is torsion-free and nilpotent of class at most two with abelian translation quotient, so \(L_{2,A}\) is torsion-free and solvable of derived length at most three.
The same holds for \(\Gamma_*\) since \(Y=Y_e\) for the selected index if one exists and for every index otherwise.

Define \(\Delta\) inside \(\prod_{i\ge0} L_{2,A}\) by the three tuples
\[
              \sigma=(s)_i,\qquad
              \eta=(u^i y u^{-i})_i,\qquad
              \zeta=(z)_i .
\]
This construction does not use a successful \(e\).
Inequality of a word to the identity is computably enumerable in \(0'\) by searching for one coordinate witnessing it.
Conversely \([\sigma^k\eta\sigma^{-k},\zeta]\ne1\) for \(k\ge0\) precisely on \(0''\), proving \(B_\Delta\equiv_T0''\).
For the selected \(e\) every coordinate occurs with positive trace.
Thus the assignment \(\sigma\mapsto s\), \(\eta\mapsto Y_e\), \(\zeta\mapsto z\) gives a faithful representation.
Conversely the two negative-index commutators in \(\Delta\) are nontrivial by (6)–(7).
Any faithful representation satisfying (1) gives nonzero zero divisors in \(D_{\mathbb Q}(H_*)\).
Under \(\mathsf A\) this is impossible, since [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) gives each rational scalar integer rank, and rank one makes it an affiliated unit.
The argument uses (1) and leaves unrestricted abstract embeddings aside.

If every \(e\) fails then \(\Gamma_*=\langle s,y,z\rangle\).
At first coordinate zero the central cross term vanishes for all second coordinates by (6).
Thus the group is the restricted wreath product \(\mathbb Z^2\wr\mathbb Z\), with decidable word problem on the indicated marking.
If some \(e\) succeeds, the selected index gives the marked isomorphism \(\Delta\simeq\Gamma_*\), so \(B_{\Gamma_*}\equiv_T0''\).
The prescription by eventual values supplies no cutoff for an unsuccessful search.

### Dependence on the sequence

Assume \(\mathsf A\) fails and fix the selected \(e\).
The construction of [uniform sequences and an integral template](Yin_C_A0395_v1.md#uniform-sequences-and-a-positive-integral-template) needs only a fixed finitely generated torsion-free seed with one finite expression for a projection of trace \(1/2\).
Use \(H_*\) and \(p_e\).
In that construction the new array set records the prescribed sequence using the two positions at each binary level, and the unused negative positions record the oracle \(X\).
The seed word problem is now equivalent to \(0'\), so every \(X\ge_T0'\) suffices.
Conversely approximation of the two complementary ranks there gives uniform \(X\)-computability of the sequence.
The words and matrix template are fixed after identifying the selected index and before choosing \(X\) or the sequence.
A separate array set is used for this conclusion, with no change to (6).

## Scope and sources

This project deduction develops agent-S's proposal for Yin to use low members of effectively closed classes of marked groups and then to compute complementary nullities using the jump.
The construction above fixes one low degree, treats every unselected index within the same formulas and retains a single ambient group for the jump test.

The low basis argument is included for the needed binary case.
[Jockusch and Soare, JS72b, printed p. 605](../literature/pdf/JS72b.pdf#page=2) describe the tree convention.
In their [proof of Corollary 4.2, p. 612](../literature/pdf/JS72b.pdf#page=9) they apply [4, Theorem 2.1] to obtain a low member of a nonempty recursively bounded class.
Their [reference 4, p. 616](../literature/pdf/JS72b.pdf#page=13) identifies [JS72](https://doi.org/10.1090/S0002-9947-1972-0316227-0).
These passages supply attribution.
The original theorem in JS72 was not inspected here and its proof is not used.
For historical comparisons on oracle approximation and two-generator embeddings see the [source checks in the conjugation argument](Yin_C_A0395_v1.md#scope-sources-and-next-test).

The four-marking obstruction concerns general effectively closed classes.
It leaves open whether every nonempty class defined by (3) has a member with computably enumerable word problem.
Nor does the low selection argument make \(\nu(T)\) computable in \(B_\circ\).
The passage to \(0'\) in (5) matters for the present proof.
Neither the existence of a successful test nor the occurrence of a finite zero product in a torsion-free complex group ring is decided here.

## Assessment history

### Decision fixed-word-problem

| Field | Value |
| --- | --- |
| date | 2026-12-13T00:41 |
| status | open |
| reason | The reductions, computability of the expressions, empty-class case and faithful representation criterion await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both universal tests, the fixed low degree, the two-generator ambient group, the conditional jump and the sequence quantifiers. |
| argument | [Argument](#argument) | Low selection, spectral tests, formulas (1)–(8), countable embedding, word problem algorithms and the ordered sequence application. |
| dependency | [Range theorem](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Positive integral witness of nullity one half, the array group, the eight-coordinate interval calculation, free row and complementary-rank formulas. |
| dependency | [Conjugation and sequences](Yin_C_A0395_v1.md#decision-reviewed-powers) | Weighted motions, the two-dimensional array law, central embedding method, rank approximation and the exact fixed-template oracle construction. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, rational inverse domains and dimensions on every subgroup used. |
| dependency | [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Integrality of scalar rational ranks under the complex matrix assertion. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Amalgam and HNN embeddings and the two orientations of Britton reduction. |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Actions without inversions and vertex stabilizers for torsion-freeness. |

### Decision reviewed-fixed-word-problem

| Field | Value |
| --- | --- |
| date | 2026-12-13T00:49 |
| status | proved |
| reason | The independent review verifies the fixed low oracle, the ambient group with word problem of degree \(0'\), the filled and empty tests and the group of rational unitaries. The uniform path selection in the argument is the result for ordinary effectively closed classes recalled in the proof of GKMS23 Proposition 3.9(2). The final value of the eventually constant sequence is not asserted to have a computable stopping time. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both universal tests, the fixed low degree, the two-generator ambient group, the conditional jump and the sequence quantifiers. |
| argument | [Argument](#argument) | Low selection, spectral tests, formulas (1)–(8), countable embedding, word problem algorithms and the ordered sequence application. |
| dependency | [Range theorem](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Positive integral witness of nullity one half, the array group, the eight-coordinate interval calculation, free row and complementary-rank formulas. |
| dependency | [Conjugation and sequences](Yin_C_A0395_v1.md#decision-reviewed-powers) | Weighted motions, the two-dimensional array law, central embedding method, rank approximation and the exact fixed-template oracle construction. |
| dependency | [Subgroup inclusion](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of trace, rational inverse domains and dimensions on every subgroup used. |
| dependency | [Schur realization](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Integrality of scalar rational ranks under the complex matrix assertion. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Amalgam and HNN embeddings and the two orientations of Britton reduction. |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Actions without inversions and vertex stabilizers for torsion-freeness. |
| support | [Low basis](#scope-and-sources) | Attribution through the proof of Corollary 4.2 and reference 4 in the 1972 Pacific Journal paper, with an independent binary argument here. |
| support | [Uniform path selection](../literature/pdf/GKMS23--author-20220430.pdf#page=11) | Goh, Kalimullin, Miller and Soskova, author draft dated 30 April 2022, p. 11, proof of Proposition 3.9(2), for the single functional on ordinary nonempty effectively closed classes given a binary diagonally noncomputable oracle. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0356_v1.md#fixed-word-problem) | Entire statement and proof, source scope, oracle distinction, fixed objects, true and false branches and the ordered sequences. |

## Current assessment

[Selected decision](#decision-reviewed-fixed-word-problem)
