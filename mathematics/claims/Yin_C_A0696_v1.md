---
author: Yin
---

# Hyperlinear nonsofic groups satisfying the integral determinant bound on every finite power

On 15 December 2026 UTC a delegated researcher for Yin obtained this construction for [A0007](../tasks/Yin_T_A0007_v4.md#contract), in an investigation of whether one can detect an involution killed by every map to a sofic group.
We adapt the [coloring groups of C576](Yin_C_A0576_v1.md#statement), using [C585](Yin_C_A0585_v1.md#conclusions) for the action on the labels, and use [the two simultaneous finite tests of C577](Yin_C_A0577_v1.md#finite-quotients-at-the-vertices) in a different central quotient.
The [choice of a machine in C590](Yin_C_A0590_v1.md#simultaneous-tests-with-finite-presentations) then imposes the determinant inequalities.

The change is to remove the letter testing an even subgroup, keep a complete dyadic central line in every edge group and divide its center by an infinite cyclic subgroup.
Before taking this quotient all relevant edge inclusions survive an odd modulus.
After taking the quotient we drop one central coordinate from the odd-modulus calculation, but keep the corresponding row coordinates.
An exact coloring, when available, supplies precisely the missing central test.

## Statement

Use the canonical trace of left convolution, summed on matrix diagonals.
Write \(D(Q)\) for
\[
        \mathcal P_Q(X)=
          (\operatorname{Tr}_n\otimes\tau_Q)(f(|X|))\ge0
         \qquad(n\ge1,\ X\in M_n(\mathbb ZQ)),\qquad
         f(0)=0,\quad f(t)=\log t\quad(t>0).
\]
Let \(S(Q)\) be the intersection of kernels of all homomorphisms from \(Q\) to sofic groups.

There exists a finitely generated group \(Q\) with deterministic polynomial-time word problem having all the following properties.

1. \(Q\) is hyperlinear and is not sofic.
   One can approximate its lifted regular trace on a finite marking by normalized traces of finite-image monomial unitary representations of the free group.
2. There is a residually finite group \(J\) and a central embedding \(Z:\mathbb Z[1/2]\to J\) with
   \[
      Q=J/Z(2\mathbb Z),\qquad
      S(Q)=Z(\mathbb Z[1/2])/Z(2\mathbb Z),\qquad
      J/Z(\mathbb Z[1/2])\ \text{residually finite}.                  \tag{1}
   \]
   In particular the indicated central involution, the image of \(Z(1)\), is nontrivial and is killed by all homomorphisms to sofic groups.
3. \(D(Q^l\times T)\) holds for every \(l\ge1\) and every sofic group \(T\).
   Before multiplying by \(T\) one may also form groups from \(Q\) by any finite number of nonempty finite direct products and restricted wreath products \(H\mapsto C\wr H\) for cyclic \(C\).
   The same determinant assertion holds for these groups and their products with \(T\).

There is a uniform family with a stronger conclusion.
Fix an effective enumeration of empty-input Turing machines \(M_i\).
From \(i\) one can compute a marking, a word algorithm, an involution \(j_i\) and a recursive presentation of a group \(Q_i\).
For every \(Q_i\), the finite-image approximations and hyperlinearity hold, and there is a covering group as in (1) with the specified central embedding and both residual finiteness properties.
The word problem has a common polynomial exponent and a computable constant depending on \(i\).
The determinant assertion holds also when starting with the entire family, allowing mixed products and repetitions.
We have
\[
       M_i\text{ halts}
          \quad\Longleftrightarrow\quad Q_i\text{ is sofic}
          \quad\Longleftrightarrow\quad
                  j_i\text{ survives in a sofic quotient of }Q_i .    \tag{2}
\]
For nonhalting indices the formula for \(S(Q_i)\) in (1) holds, and for halting indices \(S(Q_i)=1\).
These statements give positive examples in the class of [the upgraded question](../tasks/Yin_T_A0007_v4.md#upgraded-question).
They give no general implication from hyperlinearity to \(D\) and do not assume any such implication.

## Argument

### A group attached to a machine

First use an arbitrary machine \(M_e\).
The input and constructions up to the diagonal choice below are independent of any halting decision.

#### The coloring data

Use the [fixed group and coloring test in C585, conclusions 2–3](Yin_C_A0585_v1.md#conclusions).
We recall precisely the properties needed.
There is a fixed finitely generated residually finite group
\(\Lambda=F(p,q)\times\operatorname{Aut}(F_{r+2})\)
with a deterministic polynomial-time word algorithm.
The machine supplies a finite set \(S\) of distinct nonidentity positions in this group by specified words.
The set consists of the test letters in the first factor and one element from each inverse pair of a fixed symmetric generating set of a subgroup \(H_r\) of the second factor.
There is a finite alphabet \(A\), a finite free word ball \(W\) in these letters and a list of allowed patterns \(\mathcal A\subseteq A^W\).
In a left action the pattern at \(\xi\) of a coloring \(c\) has values \(\alpha_\xi(w)=c(w\xi)\).

If \(M_e\) halts there is an exact coloring on a nonempty finite \(\Lambda\)-set.
Conversely, suppose the test letters act by permutations on nonempty finite sets, with allowed patterns on a fraction tending to one.
If the letters from different factors commute up to vanishing normalized Hamming error and the \(H_r\)-letters give a sofic approximation of a quotient of \(H_r\), the machine halts.
In particular this converse applies on a sofic approximation of any image of a group containing the indicated \(\Lambda\), once we have produced the required colors there.

Prune the list as in [C576](Yin_C_A0576_v1.md#the-coloring-data).
For \(s\in S,\ w,ws\in W,\ i\in A\), if just one of \(\alpha(ws)=i,\ \alpha(w)=i\) occurs on the current list, remove all patterns realizing that condition.
Repeat until stable.
Patterns occurring in an exact coloring survive, since \(\alpha_{s\xi}(w)=\alpha_\xi(ws)\) and the operation on the finite set is a bijection.
If the resulting list is empty report a flag and stop this construction.
Write \(\mathcal A\) for the surviving nonempty list otherwise.

#### The central line at the vertex and at the edges

Set \(R=\mathbb Z[1/2]\).
Use the additive group of the free \(R\)-module
\[
             D=Rj\ \oplus\ \bigoplus_{\alpha\in\mathcal A}
                    R[\Lambda] a_\alpha,\qquad
             a=\sum_{\alpha\in\mathcal A}a_\alpha .
\]
Here \(j\) denotes a basis element.
The action of \(\Lambda\) fixes \(j\) and translates the other basis positions on the left.
For each of the tests in the pruning define
\[
           u_{s,w,i}=\sum_{\alpha(ws)=i}a_\alpha,\qquad
           v_{s,w,i}=\sum_{\alpha(w)=i}a_\alpha,\qquad
           r_{s,w,i}=s u_{s,w,i}-v_{s,w,i}.                         \tag{3}
\]
Both sums are empty or both are nonempty.
Put \(\mathcal Z=\{j\}\cup\{r_{s,w,i}:r_{s,w,i}\ne0\}\).
For each \(z\in\mathcal Z\setminus\{j\}\), the list \(j,(a_\alpha)_\alpha,z\) extends to an \(R\)-basis.
Indeed \(z\) can replace an \(s a_\alpha\) of coefficient one at a position \(s\ne1\).
Also \(a\) can replace any one \(a_\alpha\).
These are integral basis changes, made separately for each test.

Use the group \(B(D)\) of [C557](Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates).
Its nilpotent part has multiplication
\[
     (u,v,z)(u',v',z')=(u+u',v+v',z+z'+uv'),
       \qquad u\in D^3\ \text{a row},\quad
          v\in\mathbb Z^3\ \text{a column},\quad z\in D .
\]
Take its semidirect product by \(\operatorname{SL}_3(\mathbb Z)\) acting by
\((u,v,z)\mapsto(u\ell^{-1},\ell v,z)\) for \(\ell\in\operatorname{SL}_3(\mathbb Z)\).
Write \(U_k(y),V_k(n),Z(y)\) for single coordinates, so \([U_k(y),V_k(1)]=Z(y)\) with \([g,h]=ghg^{-1}h^{-1}\).
For an additive subgroup \(E\le D\), \(B(E)\) has the same unrestricted \(v,\ell\) and \(u,z\) in the indicated copies of \(E\).
The action of \(\Lambda\) on \(D\) acts on \(u,z\), fixing the other coordinates, and we take the vertex
\[
                              V=B(D)\rtimes\Lambda .
\]

Form the multiple HNN extension \(J_e\) of \(V\) with loop letters \(h\) satisfying
\[
                 h g h^{-1}=\theta_h(g)\qquad(g\in B(E_h)).
\]
Each map acts additively on \(u,z\) and fixes \(v,\ell\).
The complete list is as follows.

* For \(z\in\mathcal Z\), the letter \(b_z\) has
  \(E_{b_z}=Ra+Rz+Rj\).
  It sends \(a\) to \(a+z\) and fixes \(z,j\).
* For \(z\in\mathcal Z,\ \alpha\in\mathcal A\), the letter \(d_{z,\alpha}\) has
  \(E_{d_{z,\alpha}}=Rj+\sum_\beta R a_\beta+Rz\).
  It sends \(a_\alpha\) to \(2a_\alpha\) and fixes the other \(a_\beta\), \(z,j\).

In the case \(z=j\) use the basis member \(j\) just once.
All the \(E_h\) are \(R\)-direct summands, every \(\theta_h\) is an automorphism and
\[
                Rj\le E_h,\qquad \theta_h|_{Rj}=\mathrm{id}
                                         \quad\text{for every }h.    \tag{4}
\]
This is the reason for adding \(Rj\) also to the edges \(b_z\) for \(z\ne j\).
The multiple-loop normal form as in [C576](Yin_C_A0576_v1.md#the-group-and-its-marking) embeds the vertex.
Consequently \(C=Z(Rj)\) is a central copy of \(R\) in \(J_e\).
Define
\[
              Q(e)=J_e/Z(2\mathbb Zj),\qquad
              \bar Q(e)=J_e/C,\qquad
              \jmath(e)=Z(j)\bmod Z(2\mathbb Zj).                    \tag{5}
\]
In (1) identify \(r\) with \(rj\) on the indicated line.
The image \(\jmath(e)\) has order two.
For either quotient by \(Z(Ij)\), with \(I=2\mathbb Z\) or \(I=R\), use the same graph with vertex \(V/Z(Ij)\) and edges \(B(E_h)/Z(Ij)\).
The edge maps are still isomorphisms by (4), and the presentations agree by imposing the vertex relations for \(Z(Ij)\).
In particular membership in each edge group can be tested before quotienting, on any lift of the vertex element.

#### Marking and word problem

Use fixed generators of \(\Lambda\) and \(\operatorname{SL}_3(\mathbb Z)\), the \(V_k(1)\), the \(U_k(y),Z(y)\) for \(y=j\) or any \(a_\alpha\), and all loop letters.
These generate \(J_e\).
Indeed the inverse powers of \(d_{j,\alpha}\) give the coordinates of \(2^{-l}a_\alpha\) for every \(l\ge0\).
Adding over \(\alpha\), applying \(b_j\) and subtracting the original coordinate gives the coordinate of \(2^{-l}j\).
Translations give the remaining positions.
Thus the same marking works in both quotients.

For all three groups, use the displayed multiplication laws on vertex elements with sparse lists of dyadic entries, comparing their positions by the word algorithm in \(\Lambda\).
Keep the central entry on the \(j\)-line as a dyadic lift.
For a pinch \(h^{\pm1}g h^{\mp1}\) test whether the \(\Lambda\)-entry of \(g\) is trivial and all three row entries and the center entry are in \(E_h\).
Use the basis tests after (3).
They are independent of the chosen lift by (4).
On success apply \(\theta_h^{\pm1}\) to the entries, keep the \(v,\ell\) coordinates unchanged and multiply neighboring vertex elements.
The normal form decides the word after no more pinches are possible.
For a final vertex element use precisely the indicated central subgroup to test whether its lift becomes trivial.

For clarity the polynomial bound follows by the same accounting as in [C586](Yin_C_A0586_v1.md#the-polynomial-word-algorithm).
For an input of length \(N\) there are \(O(N+1)\) actual multiplications and pinches apart from searches for the next operation.
The total number of positions stored is \(O_e(N+1)\) since a pinch can introduce only a fixed finite set of positions.
Here the constants are computable from the machine and the finite construction.
The words representing \(\Lambda\)-entries have length at most \(N\) and each label is prefixed at most \(O(N+1)\) times, so label lengths are \(O_e((N+1)^2)\).
The affine entries \(v,\ell\) and inverse matrices have \(O_e(N+1)\) bits, being products of sublists of the original acting generators.
A power of two clearing the dyadic denominators needs exponent \(O_e(N+1)\), since only the finitely many fixed dyadic pinch maps can increase it.
Multiplication uses only sums and products of dyadic entries by integral acting entries, so the numerator bit lengths increase by \(O_e(N+1)\) per operation after allowing for the fixed pinch maps.
Thus \(O_e((N+1)^2)\) bits suffice.
Scanning all adjacent pairs for pinches and all pairs of positions for equality after each operation uses polynomially many tests with fixed nesting depth.
Together with the common exponent in C585 this gives the stated polynomial word algorithm.
In particular one can uniformly list all true relators, which gives a recursive presentation.

### Two residually finite groups

We claim that \(J_e\) and \(\bar Q(e)\) are residually finite for every nonempty pruned list.
Use any prescribed finite list of nonidentity words and choose complete reductions to normal forms.
Retain the tests of nonidentity on terminal vertex words and of nonmembership in the relevant edge groups between consecutive inverse loop letters of the reduced words.
The following maps keep every required test.

Choose a finite quotient \(\Lambda_1\) separating all the positions appearing in those vertex words, the positions \(1,s\) in (3), and any nonidentity \(\Lambda\)-entries that must stay nontrivial.
Use the quotient module \(D_1\) on the positions of \(\Lambda_1\) in place of \(\Lambda\), retaining \(j\).
Write \(E_{h,1}\) for the corresponding direct summand.
All basis and membership tests are unchanged on these lists because the relevant positions have stayed distinct.
The edge maps descend with the same formulas.
Now use a sufficiently large odd integer \(b\).
For \(J_e\) reduce both row and center entries in \(D_1/bD_1\).
For \(\bar Q(e)\) reduce the row entries in this same module, and the central entry in
\[
                            D_1/(bD_1+Rj).                           \tag{6}
\]
In each case use the reduction of \(v,\ell\) modulo \(b\) and the finite \(\Lambda_1\)-image.
These define homomorphisms of the vertex group to finite groups.
Indeed the product \(uv'\) in the center law is computed by reducing row entries into the center module and using the integer column modulo \(b\).
The action of \(\Lambda_1\) preserves the deleted line.
Take the resulting finite vertex image.

An additive entry in \(E_{h,1}\) is killed by the full reduction precisely on \(b E_{h,1}\), by the direct summand property.
For the center reduction (6) the kernel on \(E_{h,1}\) is \(b E_{h,1}+Rj\), using (4).
The two subgroups are preserved in both directions by \(\theta_h\).
Since \(v,\ell\) are unchanged, the edge correspondences induce isomorphisms of their finite images.
For a prescribed entry outside \(E_{h,1}\), a nonzero component on a fixed free complement survives for all sufficiently large odd \(b\), since a nonzero dyadic rational does so.
This also handles (6) because the whole line \(Rj\) is in \(E_{h,1}\).
Likewise the nonidentity entries of any terminal vertex word are detected on the chosen quotient, testing central entries off \(Rj\) for (6).
Thus the map to the multiple HNN extension of the finite vertex group with these induced loop isomorphisms keeps the specified words nontrivial by normal form.

The [finite path argument of C577](Yin_C_A0577_v1.md#the-permutation-model) gives a finite image of this extension detecting the resulting finite list.
Briefly, in its left regular action take the finite union of vertex group orbits of the points visited when evaluating the chosen words at the identity.
Each loop letter restricts to a partial bijection between unions of orbits of the source and target edge groups.
It intertwines these two actions.
The remaining orbits are free and have equal cardinalities on both sides, so pair them and extend the partial bijection equivariantly.
The resulting permutations satisfy the relations and preserve every prescribed path, including its endpoint.
This proves residual finiteness.
In the case of \(J_e\) we may also insist that the whole finite vertex group embeds in the last finite image, by including all its nonidentity elements in the list.
In particular for **any** sufficiently large odd \(b\) one may prescribe that the image of \(C\) is the cyclic group of order \(b\) with \(Z(rj)\mapsto r\bmod b\).

### Hyperlinearity with the central character specified

The cover just proved residually finite is hyperlinear by the regular representations of its finite quotients.
Since \(Z(2\mathbb Zj)\) is central, [Thom, Remark 3.5, printed p. 205](../literature/pdf/Tho10.pdf#page=11) gives hyperlinearity of \(Q(e)\).
On 15 December 2026 UTC we checked the statement and the argument from [Lemma 3.4 on p. 204](../literature/pdf/Tho10.pdf#page=10) in the published edition.
There is also a direct proof here, which will give the stronger assertion about finite-image models.

Use the [character construction of C467](Yin_C_A0467_v1.md#selected-characters) with the central parameter divided by two.
Enumerate \(J_e\).
For \(n\ge1\) take a finite quotient of \(\bar Q(e)\) detecting the classes outside \(C\) among the first \(n\) terms.
Also use a finite quotient of \(J_e\) in which \(C\) maps to \(\mathbb Z/b_n\mathbb Z\) by reduction, for \(b_n=2^{2n}+1\), omitting any initial terms if needed.
In their joint image \(T_n\), the image \(C_n\) of \(C\) is still this cyclic group since the first quotient kills \(C\).
The first quotient also ensures that each fixed element outside \(C\) eventually maps outside \(C_n\).

For \(0\le k<2^n\) take the character
\[
          \chi_k(Z(rj))=\exp\!\left(
                    2\pi\mathrm i k\,\frac{(r/2\bmod b_n)}{b_n}\right)
\]
of \(C_n\), well-defined since \(2\) is invertible modulo \(b_n\).
For a section \(s:T_n/C_n\to T_n\) write \(g s(x)=s(gx)c(g,x)\).
The representation \(e_x\mapsto\chi_k(c(g,x))e_{gx}\) is monomial and of finite image.
Indeed the section factors satisfy \(c(gh,x)=c(g,hx)c(h,x)\), and only roots of unity of order dividing \(b_n\) occur.
It is scalar on \(C_n\) with the chosen character and has trace zero off \(C_n\) by the left action on cosets.
Take the direct sum for these \(2^n\) values of \(k\) and pull it back to \(J_e\), denoting the representation by \(\rho_n\).

For \(r/2=a/2^d,\ a\in\mathbb Z,\ d\ge0\), and \(n\ge d\), we have
\[
       \chi_k(Z(rj))=
          \exp(-2\pi\mathrm i k a/2^d)
          \exp(2\pi\mathrm i k a/(2^d b_n)).
\]
Indeed \(1-b_n=-2^{2n}\) is divisible by \(2^d\), so \(a(1-b_n)/2^d\) represents the required residue.
The second factor tends to one uniformly over \(k\) since \(2^n/b_n\to0\).
The mean of the first factor is one for \(r\in2\mathbb Z\) and zero otherwise by finite geometric summation.
Consequently
\[
                 \operatorname{tr}\rho_n(g)
                       \longrightarrow \mathbf1_{Z(2\mathbb Zj)}(g)    \tag{7}
\]
for each \(g\in J_e\), with normalized matrix trace here.
A section \(Q(e)\to J_e\) taking the identity to the identity gives asymptotically multiplicative unitary maps, since every fixed multiplicative defect is in \(Z(2\mathbb Zj)\) and squared normalized Hilbert–Schmidt distance from the identity is \(2-2\operatorname{Re}\operatorname{tr}\).
Their traces tend to zero on every nonidentity element.
Equivalently, composing with the marking epimorphism from the free group to \(J_e\) gives the asserted finite-image representations approximating the lifted regular trace of \(Q(e)\).
They do not have to factor through \(Q(e)\).

### A sofic image detecting the involution forces halting

Suppose a homomorphism from \(Q(e)\) to a sofic group keeps \(\jmath(e)\) nontrivial.
Use a sofic approximation of the image with left actions and denote by \(\tau_g\) the permutations for the indicated group elements.
We adapt [the order comparison of C576](Yin_C_A0576_v1.md#comparison-of-the-central-orders), with the initial positive exponent supplied by the actual involution.

Let \(D_0\) be the integral span of \(j\), the \(a_\alpha\) and the \(s a_\alpha\) for \(s\in S\).
For \(Z(y)\) in the image of \(B(D_0)\), write \(k_\xi(y)\) for the exponent of two in the order of its finite class at a uniform vertex \(\xi\), in the notation of [C556](Yin_C_A0556_v1.md#statement).
Here are the hypotheses for those simultaneous tests.
The groups \(B(D_0)\) and \(B(\mathbb Zy)\) needed for the finitely many comparisons have property (T) by [C557](Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates).
Their images still have this property.
All compared \(Z(y)\) are central in the relevant groups.
For a specified loop action \(h:y\mapsto y'\) with \(y,y'\in D_0\) in its domain and image, the relations on \(U_k(y),Z(y)\), the \(V_k(1)\) and the linear generators take the image of \(B(\mathbb Zy)\) onto that of \(B(\mathbb Zy')\).
For the letter \(s\in S\) the same holds from \(y\) to \(s y\) when \(y\) is a sum of the \(a_\alpha\).
C556 applied to these smaller groups and their inclusions in the common larger group gives
\[
                         k_{\tau_h\xi}(y')=k_\xi(y)                  \tag{8}
\]
outside a proportion tending to zero, including the stated \(s\)-tests.
Use its common subsequence for all fixed tests.
Within the common center the power and sum rules of C556 hold with the same probability convention.
In particular
\[
                               k_\xi(j)=1
\]
with probability \(1-o(1)\) since \(\jmath(e)\) has order two in the image.
No commutator test for an additional loop is required.

Put \(p_\alpha=k_\xi(a_\alpha)\).
Fix \(z\in\mathcal Z\) and \(\alpha\in\mathcal A\).
At the inverse permutation for \(d_{z,\alpha}\), (8) and the doubling rule replace \(p_\alpha\) by \(\max(0,p_\alpha-1)\) while leaving \(k_\xi(z)\) and all \(p_\beta\) with \(\beta\ne\alpha\) unchanged, up to \(o(1)\) error in probability.
For \(M=\max(1,k_\xi(z))\) or \(M=\max(1,p_\beta)\) with \(\beta\ne\alpha\), compare the event \(p_\alpha<M\) before and after that permutation.
The difference after the stated replacement is exactly the event \(p_\alpha=M\).
Preservation of the uniform law therefore gives \(\Pr[p_\alpha=M]=o(1)\).
This excludes positive ties among the \(p_\alpha\)'s and between any \(p_\alpha\) and \(k_\xi(z)\).

Thus \(k_\xi(a)\) equals the maximum of the \(p_\alpha\)'s with probability \(1-o(1)\).
For a positive maximum use the sum rule at its unique maximizer, and for a zero maximum use the upper bound for a sum.
In particular
\[
   \Pr[k_\xi(a)=k_\xi(z)>0]=o(1),\qquad
   \Pr[k_\xi(a+z)=k_\xi(z)>0]=o(1).
\]
The second statement uses (8) for \(b_z\), which sends \(a\) to \(a+z\) and fixes \(z\).
If \(k_\xi(a)<k_\xi(z)\), the sum rule would give \(k_\xi(a+z)=k_\xi(z)>0\).
Take first \(z=j\) and then all \(z\).
With probability \(1-o(1)\) there is a unique maximizing pattern \(\alpha_\xi\) with
\[
                      p_{\alpha_\xi}=k_\xi(a)>k_\xi(z)
                                         \quad(z\in\mathcal Z).       \tag{9}
\]

Assign any surviving pattern on exceptional vertices.
For \(\eta=\tau_s\xi\) use (9) at both vertices.
For every \(w,ws\in W\) we have
\(sa=a+\sum_i r_{s,w,i}\).
All summands in the error have smaller exponents than \(a\) at \(\eta\).
Therefore, outside vanishing exceptions,
\[
       k_\xi(a)=k_\eta(sa)=k_\eta(a),\qquad
       k_\xi(u_{s,w,i})=k_\eta(v_{s,w,i}+r_{s,w,i})
\]
by (8).
The left side of the second identity reaches the common maximum exactly for \(i=\alpha_\xi(ws)\).
The right side does so exactly for \(i=\alpha_\eta(w)\), by the strict comparison with \(r_{s,w,i}\).
Hence \(\alpha_{\tau_s\xi}(w)=\alpha_\xi(ws)\).
Only a fixed finite set of comparisons is needed.
Use the relation at inverse images for inverse letters and iterate from the rightmost letter of each reduced word.
A union bound over the finitely many prefixes gives that the coloring \(\xi\mapsto\alpha_\xi(1)\) has pattern \(\alpha_\xi\) on a fraction tending to one.
The permutations from the two factors of \(\Lambda\) commute up to vanishing normalized Hamming error.
The designated generators of \(H_r\) restrict to a sofic approximation of its image since the approximation is that of the whole image of \(Q(e)\).
The converse in C585 now gives halting.

#### The common kernel in the nonhalting case

The quotient \(\bar Q(e)\) is residually finite, so
\(S(Q(e))\subseteq C/Z(2\mathbb Zj)\).
On the covering group \(J_e\), doubling the row and center entries and fixing the other coordinates, the acting letters and the loops gives an automorphism.
Its inverse halves both entries, and all prescriptions commute with the linear maps on the edges.
It induces an epimorphism \(\delta:Q(e)\to Q(e)\) with kernel generated by \(\jmath(e)\).
Its \(k\)-th power has kernel \(Z(2^{1-k}\mathbb Zj)/Z(2\mathbb Zj)\).

For a nonhalting machine every homomorphism to a sofic group kills \(\jmath(e)\) by the preceding proof.
It therefore factors through \(\delta\), and the new map from the same group again kills \(\jmath(e)\).
Repeating shows it kills every \(\ker\delta^k\).
Their union is \(C/Z(2\mathbb Zj)\), which proves the equality in (1).

### Soficity in the presence of an exact coloring

Now suppose the pruned list has an exact model on a nonempty finite \(\Lambda\)-set \(X\).
This holds whenever \(M_e\) halts.
We prove soficity of the **whole** \(Q(e)\).
Only a finite list of word tests will be fixed at one time.

#### Finitely many positions and the acting kernel

Use the [finite positions and kernel description of C577](Yin_C_A0577_v1.md#the-kernel-of-the-permutation-action).
Choose finite quotients \(\Lambda_n\) separating \(1,S\) and eventually every prescribed finite subset of \(\Lambda\), through which the action on \(X\) factors.
Take a product of the corresponding separating image and the action on \(X\), using its image as the new quotient.
Replace the position module by
\[
           D_n=Rj\ \oplus\ \bigoplus_{\alpha\in\mathcal A}
                                  R[\Lambda_n]a_\alpha .
\]
Keep the acting group \(\Lambda\) itself, now acting through \(\Lambda_n\).
The resulting graph has vertex
\[
                  (B(D_n)/Z(2\mathbb Zj))\rtimes\Lambda
\]
and the same loop letters on the images of their edge modules, with the same central quotient.
Denote its group by \(Q_n\).
The map from \(Q(e)\) is a homomorphism since the formulas on the edge bases still hold.
It eventually separates any prescribed finite table.
Indeed the positions in its chosen reduced words, together with \(1,S\), stay distinct whenever they originally were.
The basis tests excluding pinches and all tests of nonzero entries are unchanged, and the central line and its subgroup \(2\mathbb Zj\) are unchanged.
This is the normal form argument for the two residually finite groups before applying any odd modulus.

Fix \(n\) and put \(\Lambda_0=\ker(\Lambda\to\Lambda_n)\).
Consider the kernel of \(Q_n\to\Lambda_n\) killing all loop letters and the \(B\)-coordinates.
It has vertex
\[
                         V_0=(B(D_n)/Z(2\mathbb Zj))\times\Lambda_0
\]
and loops indexed by the letters \(t=c h c^{-1}\), using one representative \(c\in\Lambda\) of each member of \(\Lambda_n\) and each original loop \(h\).
Write \(E_t=c E_{h,n}\), \(\theta_t=c\theta_h c^{-1}\) on \(E_t\), where \(E_{h,n}\) is the corresponding summand in \(D_n\).
The incident group is \(B(E_t)/Z(2\mathbb Zj)\).
Indeed moving coset representatives to the right in a word proves generation.
In the expanded word, a pinch involving \(c h^{\pm1}c^{-1}\) and \(c'h^{\mp1}(c')^{-1}\) with \(v\in V_0\) between them would require \(c^{-1}v c'\) in the original incident group.
Projecting to \(\Lambda_n\) forces \(c=c'\).
The remaining condition is exactly the claimed translated edge test, proving the description by normal form.

#### The coloring states

Let \(p_\alpha\) be the indicator of the set of points of pattern \(\alpha\) on \(X\), and let \(\mathbf1\) be the constant function one.
Use the equivariant \(R\)-linear map from [C577, (4)](Yin_C_A0577_v1.md#the-action-on-the-coloring-coordinates)
\[
 \begin{split}
      P:D_n&\longrightarrow\mathcal T=(R^X)^2,\\
      j&\longmapsto(0,\mathbf1),\qquad
      g a_\alpha\longmapsto(g p_\alpha,0),
 \end{split}                                                         \tag{10}
\]
where the action on functions uses pullback by the inverse.
Then \(P(a)=(\mathbf1,0)\), and \(P(r_{s,w,i})=0\) by the exact coloring relation.
For each translated loop there is an automorphism \(M_t\) of \(\mathcal T\) with
\[
                        P\theta_t(y)=M_tP(y)\qquad(y\in E_t).
\]
Before translating, use the following maps.

* For \(d_{z,\alpha}\) double the first coordinate on the support of \(p_\alpha\), keeping the second coordinate fixed.
  The supports of the \(p_\beta\) are disjoint, and the fixed \(z\) maps to zero or \(P(j)\).
* For \(b_j\) use the shear \((f,g)\mapsto(f,g+f)\).
* For \(b_z\) with \(z\ne j\) use the identity.
  This agrees on all of \(Ra+Rz+Rj\) since \(P(z)=0\) and \(j\) is fixed.

Translate by conjugating these prescriptions by the permutation action of \(c\).
The group \(M\) generated by all \(M_t\) fixes \(P(j)\) and lies in the product of triangular groups of [C557](Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter).
Use nonempty finite right Følner sets \(\Omega\subset M\) as in C577.
For an internal step \(m\mapsto m'=mM_t^{-1}\) we have
\[
                           m' P\theta_t(y)=mP(y)
                                                  \quad(y\in E_t).    \tag{11}
\]
For any fixed finite list of paths in these letters and their inverses, the proportion of initial states for which some path leaves \(\Omega\) can be made arbitrarily small, by a union bound over the finitely many partial products.

#### Two reductions with different roles

Fix the tested words in the kernel, with complete reductions, including the vertex multiplications, the tests excluding pinches and both sides of each prescribed pinch.
Choose \(q\ge0\) so all the required row and center entries have lifts in the lattice \(D^{(q)}\) with coefficients in \(2^{-q}\mathbb Z\) in the original basis of \(D_n\).
Use the vertex subgroup
\[
                         V^{(q)}=(B(D^{(q)})/Z(2\mathbb Zj))\times\Lambda_0 .
\]
For an odd \(b\) and \(m\in\Omega\) define two maps on \(y\in D^{(q)}\) by
\[
 \begin{split}
  \rho_m^u(y)
      &=\big(y\bmod bD_n,\ mP(y)\bmod 2\mathbb Z^{2|X|}\big),\\
  \rho_m^z(y)
      &=\big(y\bmod (bD_n+Rj),\ mP(y)\bmod 2\mathbb Z^{2|X|}\big).
 \end{split}                                                         \tag{12}
\]
The superscripts refer respectively to each row entry and to the center.
The first components lie in the indicated quotients of \(D_n\).
The second components only use an additive quotient of \(\mathcal T\).
Both maps have finite image since there are finitely many basis entries with bounded dyadic denominators for each fixed \(q,m\).
There is a natural homomorphism from the row image onto the center image forgetting the \(j\)-coordinate of the first component.
In particular the pairing term \(uv'\) in the center law is computed by this homomorphism followed by integral linear combination.
The center map kills \(2\mathbb Zj\) since \(mP(j)=(0,\mathbf1)\).

Reduce \(v,\ell\) modulo a common multiple of \(b\) and all the exponents of the finite additive images, large enough to retain the required nonidentity tests on those acting entries.
Use a fixed separating finite image of \(\Lambda_0\) for the required list.
These choices give homomorphisms \(\sigma_m:V^{(q)}\to F_m\) onto their finite images.
Indeed the common modulus suffices for the integral pairings and linear actions, and \(\Lambda_0\) acts trivially.
No congruence in the first component of the center map in (12) is imposed on the row in place of its full first component.

For each internal step in (11) set
\[
               E_t^-=E_t\cap D^{(q)}\cap\theta_t^{-1}(D^{(q)}),
                      \qquad E_t^+=\theta_t(E_t^-).
\]
These additive groups include \(2\mathbb Zj\) by (4).
We check the two requirements of the finite permutation construction.

1. For \(g\in B(E_t^-)/Z(2\mathbb Zj)\), the assignment
   \[
                   \sigma_m(g)\longmapsto\sigma_{m'}(\theta_t g)     \tag{13}
   \]
   is an isomorphism between the indicated subgroup images, with target the image of \(B(E_t^+)/Z(2\mathbb Zj)\).
   For the first row component the zero condition before intersecting with the lattice is membership in \(b E_t\).
   For the first center component it is membership in \(b E_t+Rj\), since \(E_t\) is an \(R\)-direct summand and contains \(Rj\).
   Both tests are invariant in both directions under \(\theta_t\).
   This argument uses the tests in \(D_n\) and makes no assertion that doubling preserves the lattice \(D^{(q)}\) bijectively.
   For both second components (11) gives equality of the values.
   The remaining coordinates are unchanged.
   Thus the two kernel tests agree, as required for (13).
   All prescribed pinches are covered by the choice of \(q\), including inverse pinches using \(E_t^+\).
2. For all sufficiently large odd \(b\), each required nonidentity vertex word stays nontrivial in every \(F_m\), and each prescribed vertex exclusion from the edge stays outside the corresponding image in (13) on its tested side.
   For a nontrivial acting coordinate use its chosen quotient.
   For a nonzero row entry or a center entry nonzero modulo \(Rj\) use the first component of (12).
   The only remaining nonidentity case is a pure central entry \(\lambda j\), \(\lambda\notin2\mathbb Z\).
   Its second component is exactly the class of \((0,\lambda\mathbf1)\) for every \(m\), nonzero since \(X\ne\varnothing\).
   For an exclusion from the edge, a nonidentity \(\Lambda_0\)-entry is already detected.
   Otherwise some row or center entry has a nonzero component in a free complement of \(E_t\).
   This component remains nonzero after all sufficiently large odd reductions, as in (6).
   Even the first component of the center map in (12) retains this test by (4).
   It excludes membership in the image of the whole module \(E_t\) in that component, hence also excludes either of its relevant lattice subgroups.

#### The permutation approximation

Use [C577, (10) and the permutation argument](Yin_C_A0577_v1.md#the-permutation-model) with (13).
Take the finite group \(\prod_{m\in\Omega} F_m\), and use a multiple HNN extension with one loop letter \(t_m\) for each internal step \(m\mapsto m'\), implementing (13) between those two factors.
Write \(\iota_m\) for the factor inclusions.
Read a tested word from right to left starting at a state \(m\).
A vertex element \(g\) contributes \(\iota_m(\sigma_m(g))\) and keeps the state fixed.
An internal forward step contributes \(t_m\), and its reverse contributes \(t_m^{-1}\).
Multiply the contributions on the left in the order read.
Every prescribed multiplication or pinch keeps the value of the reading, and a reduced word with a loop stays reduced by the second requirement above.
A reduced nonidentity vertex word is also detected.
These statements use only paths remaining inside \(\Omega\).
Take the finite list of paths for the original words and all their reductions in choosing the Følner set.

The finite path argument used for residual finiteness gives a finite image \(F\) of this auxiliary group detecting every nontrivial reading in the finite tests.
Use \(\Omega\times F\) with the state changes just given and left multiplication by the images of the contributions.
Complete the partially defined loop bijections arbitrarily between the remaining fibers and use their inverses for reverse steps.
On every good initial fiber an identity fixes all points, and a nonidentity fixes none.
The fraction of excluded states is arbitrarily small.
Choosing words for products and distinctions of a finite table therefore gives soficity of the kernel.
By [the finite extension argument of C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) the whole \(Q_n\) is sofic.
Each finite table of \(Q(e)\) embeds in some \(Q_n\) by the first step, so \(Q(e)\) is sofic.

### A single choice imposing the integral bounds

We now choose the machine inputs to the preceding construction.
The simultaneous choice follows the [diagonal program of C590](Yin_C_A0590_v1.md#simultaneous-tests-with-finite-presentations).
We give the specification because the determinant conclusion concerns the special groups selected by this step.

Let \(e(x,i)\) be the computable index of the empty-input machine simulating the program with code \(x\) on the pair \((x,i)\).
For every \(x\), consider all the finite constructions using \(Q(e(x,i))\) for any \(i\), finite nonempty direct products and operations \(H\mapsto C\wr H\) for nontrivial finite or infinite cyclic \(C\).
Here \(C\wr H=C^{(H)}\rtimes H\) uses left translation of the sites.
The use of a letter \(C\) for a cyclic lamp in this section is independent of the central line above.
Include the starting groups themselves.
Let \(\mathcal E(x)\) be the disjunction of the following two conditions.

* The pruned list for some \(e(x,i)\) is empty.
* One of the groups so constructed from indices with nonempty pruned lists fails \(D\).

This disjunction is uniformly semidecidable.
Indeed the initial constructions and the flag test are computable without waiting for any machine to halt.
The words in each direct product can be checked coordinatewise.
In a wreath product store the finite list of lamp values and compare their sites using the word algorithm in the top group, as in C590.
Thus the markings and word algorithms in the whole list are computable.
For each integral square word matrix \(X\) choose an integer \(M\ge1\) at least the square of the sum of absolute coefficients.
Use the [rational polynomials of C466, (2)–(3)](Yin_C_A0466_v1.md#a-rational-logarithm-approximation).
On \([0,M]\) they decrease pointwise to \(f\), including value zero at zero.
Their unnormalized regular traces on \(X^*X\) are exact rationals computable by the word algorithm and tend down to \(2\mathcal P(X)\).
A violation is detected by a strictly negative such trace.
All lists of tests can be run in parallel by dovetailing.
In particular this test requires no prior decision of injectivity.

Take \(d\) to be the code of the following program on \((x,i)\).
It runs \(M_i\) and the semidecision of \(\mathcal E(x)\) in parallel and halts upon the first termination.
Then by construction
\[
           M_{e(d,i)}\text{ halts}
               \quad\Longleftrightarrow\quad
                    M_i\text{ halts or }\mathcal E(d)\text{ holds}.   \tag{14}
\]
If \(\mathcal E(d)\) held, all these machines would halt.
No flag would occur, and every \(Q(e(d,i))\) would be sofic by the exact coloring implication.
All the groups tested in the second condition would also be sofic.
For the cyclic wreath steps use [C587, the finite permutation construction](Yin_C_A0587_v1.md#finite-cyclic-coordinates) for finite cyclic lamps.
For an infinite cyclic lamp first reduce the finitely many lamp values involved in a table modulo a sufficiently large integer, including their differences, preserving the table and all distinctions.
Finite direct products use products of permutation models.
By the [sofic determinant theorem](../audits/literature/ES05/Yin_U001.md#es05-u001) none of these groups could fail \(D\), a contradiction.
Thus \(\mathcal E(d)\) is false.

Set \(Q_i=Q(e(d,i))\) and \(j_i=\jmath(e(d,i))\) in the corresponding central quotient.
All these groups are defined.
They satisfy the two covering assertions and hyperlinearity irrespective of \(i\).
The selected determinant bounds follow directly from the second condition being false, and [the product argument of C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) allows multiplication by any further sofic group.
By (14), the exact coloring implication and the obstruction (8)–(9), we obtain (2), and the computation of the common kernel gives (1) at every nonhalting index.
Taking any explicit machine with an infinite loop supplies the single example.
The family and its algorithm do not require a search for a machine with undecided behavior.

In particular for each of the groups in the list before taking the additional sofic factor, the [comparison of two rational evaluations in C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) applies at every prime.
The list includes the required cyclic wreath products.
Thus these groups have stably finite group algebras over all fields by [the same argument](Yin_C_A0587_v1.md#quantitative-comparison-and-consequences).

### Scope

The numerical tests of C466 apply here to the actual regular trace on the selected group.
The representations in (7) prove hyperlinearity using only convergence of the traces of fixed words.
They are chosen independently of the determinant tests.
For instance on the lift of \(1+\jmath(e)\) the normalized ordinary logarithms in (7) tend to \(-\infty\), although the omitted-zero logarithm in \(Q(e)\) is \((\log 2)/2\).
Indeed the phases for \(\jmath(e)\) equal \((-1)^k\exp(\pi\mathrm i k/b_n)\).
They never equal \(-1\), and for half the summands the absolute value after adding one is at most \(\pi 2^n/b_n\), with the rest bounded by two.
In \(Q(e)\) the element \((1+\jmath(e))/2\) is a projection of trace \(1/2\).

The examples have the dyadic central subgroup and the undetected involution of the type occurring in [C467](Yin_C_A0467_v1.md#statement).
We have not obtained from this shared subgroup a homomorphism from either of [the dyadic groups in C659](Yin_C_A0659_v1.md#the-determinant-question-on-the-common-kernel) detecting its involution.
The argument does not decide the determinant bound for those particular groups.
It also does not assert finite presentability of the groups just constructed.
On 15 December 2026 UTC a web and arXiv search concerning hyperlinear nonsofic groups and the integral determinant conjecture returned the dyadic groups of Burton and Juschenko and the separate determinant question for invariant random subgroups.
We did not identify this simultaneous group conclusion in that search.
No priority claim is intended.

## Current assessment

[Selected decision](#decision-reviewed-hyperlinear-family)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:15 |
| status | open |
| reason | The construction keeps an actual involution and the entire central dyadic line on every edge, with one coordinate deleted only in the odd-modulus center calculation. The cover, obstruction, sofic case and one program imposing every indicated determinant bound require review as a single chain. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A hyperlinear nonsofic group, the central quotient and its common kernel, deterministic polynomial word problem, simultaneous product and wreath determinant assertions and the selected family. |
| argument | [Argument](#argument) | Coloring input, modified groups and word algorithms, both finite separations, monomial representations, detection obstruction and permutation construction. |
| argument | [Simultaneous choice](#a-single-choice-imposing-the-integral-bounds) | The single semidecision, construction on its own code, all stated products and lamps, extra sofic factor and evaluation consequences. |
| argument | [Scope](#scope) | Loss of logarithms in the monomial models and the separate determinant questions on the other groups. |
| dependency | [C585](Yin_C_A0585_v1.md#conclusions) | Conclusions 2–3, including the fixed acting group, exact finite coloring, approximation converse and computability. |
| dependency | [C576](Yin_C_A0576_v1.md#the-group-and-its-marking) | Pruning and normal forms, with [the comparison of orders](Yin_C_A0576_v1.md#comparison-of-the-central-orders) started here from an actual involution. |
| dependency | [C557](Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates) | The groups with integral columns, their property (T) at finite rank and the triangular action in [the sofic construction](Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter). |
| dependency | [C586](Yin_C_A0586_v1.md#the-polynomial-word-algorithm) | Polynomial bound for dyadic arithmetic and reductions. |
| dependency | [C577](Yin_C_A0577_v1.md#the-kernel-of-the-permutation-action) | Kernel and coloring coordinates, the finite tests with the modified center maps here and [the permutation construction](Yin_C_A0577_v1.md#the-permutation-model). |
| dependency | [C467](Yin_C_A0467_v1.md#selected-characters) | Character construction with the new central normalization and finite-image approximation. |
| dependency | [C556](Yin_C_A0556_v1.md#statement) | Simultaneous laws on powers, sums, nested subgroups, conjugation and elements of known order on the expanding components. |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Extension of soficity to a finite-index overgroup. |
| dependency | [C590](Yin_C_A0590_v1.md#simultaneous-tests-with-finite-presentations) | Simultaneous program and word tests applied to the new family. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial tests for a negative omitted-zero logarithm. |
| dependency | [Elek and Szabó](../audits/literature/ES05/Yin_U001.md#es05-u001) | Integral determinant bound on sofic groups. |
| dependency | [C587](Yin_C_A0587_v1.md#finite-cyclic-coordinates) | Soficity for finite cyclic lamps and [the two evaluations](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) with their consequences. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | An additional sofic direct factor for each group with the bound. |
| support | [Thom](../literature/pdf/Tho10.pdf#page=11) | Remark 3.5 on central quotients, with a direct construction here. |
| support | [C659](Yin_C_A0659_v1.md#the-determinant-question-on-the-common-kernel) | Distinguishing the two other dyadic examples. |

### Decision reviewed-hyperlinear-family

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:32 |
| status | proved |
| reason | The implication from a detected involution forces halting while the converse gives a permutation approximation. The simultaneous semidecision enforces the inequalities on the actual regular traces. I accept the result with the characteristic-zero citation supplied here. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A hyperlinear nonsofic group, the central quotient and its common kernel, deterministic polynomial word problem, simultaneous product and wreath determinant assertions and the selected family. |
| argument | [Argument](#argument) | Coloring input, modified groups and word algorithms, both finite separations, monomial representations, detection obstruction and permutation construction. |
| argument | [Simultaneous choice](#a-single-choice-imposing-the-integral-bounds) | The single semidecision, construction on its own code, all stated products and lamps, extra sofic factor and evaluation consequences. |
| argument | [Scope](#scope) | Loss of logarithms in the monomial models and the separate determinant questions on the other groups. |
| dependency | [C585](Yin_C_A0585_v1.md#conclusions) | Conclusions 2–3, including the fixed acting group, exact finite coloring, approximation converse and computability. |
| dependency | [C576](Yin_C_A0576_v1.md#the-group-and-its-marking) | Pruning and normal forms, with [the comparison of orders](Yin_C_A0576_v1.md#comparison-of-the-central-orders) started here from an actual involution. |
| dependency | [C557](Yin_C_A0557_v1.md#heisenberg-groups-with-several-central-coordinates) | The groups with integral columns, their property (T) at finite rank and the triangular action in [the sofic construction](Yin_C_A0557_v1.md#soficity-of-the-group-with-the-extra-letter). |
| dependency | [C586](Yin_C_A0586_v1.md#the-polynomial-word-algorithm) | Polynomial bound for dyadic arithmetic and reductions. |
| dependency | [C577](Yin_C_A0577_v1.md#the-kernel-of-the-permutation-action) | Kernel and coloring coordinates, the finite tests with the modified center maps here and [the permutation construction](Yin_C_A0577_v1.md#the-permutation-model). |
| dependency | [C467](Yin_C_A0467_v1.md#selected-characters) | Character construction with the new central normalization and finite-image approximation. |
| dependency | [C556](Yin_C_A0556_v1.md#statement) | Simultaneous laws on powers, sums, nested subgroups, conjugation and elements of known order on the expanding components. |
| dependency | [C555](Yin_C_A0555_v1.md#passing-to-systems-on-torsion-free-groups) | Extension of soficity to a finite-index overgroup. |
| dependency | [C590](Yin_C_A0590_v1.md#simultaneous-tests-with-finite-presentations) | Simultaneous program and word tests applied to the new family. |
| dependency | [C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) | Decreasing polynomial tests for a negative omitted-zero logarithm. |
| dependency | [Elek and Szabó](../audits/literature/ES05/Yin_U001.md#es05-u001) | Integral determinant bound on sofic groups. |
| dependency | [C587](Yin_C_A0587_v1.md#finite-cyclic-coordinates) | Soficity for finite cyclic lamps and [the two evaluations](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) with their positive-characteristic consequences. |
| dependency | [C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | An additional sofic direct factor for each group with the bound. |
| support | [Thom](../literature/pdf/Tho10.pdf#page=11) | Remark 3.5 on central quotients, with a direct construction here. |
| support | [C659](Yin_C_A0659_v1.md#the-determinant-question-on-the-common-kernel) | Distinguishing the two other dyadic examples. |
| dependency | [C590 on fields](Yin_C_A0590_v1.md#evaluation-at-every-prime) | The characteristic-zero part of the stable finiteness consequence uses the embedding of a finitely generated field in the complex numbers. This supplements the reference to C587 in the last paragraph before Scope. |
| support | [Ozawa](../literature/pdf/Oza04.pdf#page=23) | Proposition 7.1 for general countable groups. |
| support | [Pestov](../literature/pdf/Pes08.pdf#page=20) | Theorem 8.5 for general countable groups. The [Rădulescu comparison](../literature/pdf/Rad08.pdf#page=4) alone assumes infinite nonidentity conjugacy classes. |
| review | [R647](../audits/reviews/Yin_R_A0647_v1.md#finding) | Independent review of the construction and diagonal selection, mixed tests, central kernel, word bounds and field conclusions. |
