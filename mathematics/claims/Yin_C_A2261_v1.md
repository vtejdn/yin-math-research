---
author: Yin
---

# Generating pairs that become free on every fixed finitely generated subgroup of infinite index

I obtained this result for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It tests how much the torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) problems can be localized on free subgroups.
The marked groups below can be a single fixed finitely presented torsion-free group with all finite-dimensional linear images trivial.
One can also keep the rank residue monoid tests for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).

## Statement

### A sequence of generating pairs

Let \(Q\) be torsion-free with a finite ordered generating list of length \(n\), and take **one** group \(G=G(Q)\) with pair \(g,h\) from [C2252](Yin_C_A2252_v1.md#two-generators).
Let \(F=F(A,B)\) be free with the indicated basis, and put
\[
  \sigma(A)=AB,\quad \sigma(B)=A,\qquad
  w_j=\iota\sigma^j(A),\quad m_j=|w_j|,\qquad m_0=1,\quad m_1=2,\quad
  m_{j+2}=m_{j+1}+m_j .
\]
Here \(\iota\) fixes \(A\) and inverts \(B\).
There are epimorphisms \(\pi_j:F\to G\), \(j\ge4\), given by fixed changes of free basis followed by \(A\mapsto g,\ B\mapsto h\).
Write \(X_j=\pi_j(A),\ Y_j=\pi_j(B)\).
The following hold simultaneously.

1. Every nonempty cyclically reduced relation of the pair contains \(w_j\) or its inverse as a cyclic subword.
   Every freely nontrivial product of at most \(m_j/4\) powers of \(A,B\), with **unrestricted exponents**, survives.
   There is a nontrivial relation of ordinary length at most \(C_n m_j\) with \(C_n\) independent of \(Q\).
2. The pairs \((X_j^a,Y_j)\) and \((X_j,Y_j^a)\) freely generate for **every** integer \(|a|\ge2\).
   The positive monoid on \(X_j,Y_j\) is free.
3. For each fixed finitely generated infinite-index subgroup \(K\le F\), \(\pi_j|_K\) is injective for all sufficiently large \(j\).
   More precisely it suffices that \(j\ge 3s+1\) if \(K\) is given by the based loops of a connected graph with \(s\) vertices labelled by \(A,B\), with at most one incoming and one outgoing edge at every vertex for each letter, and with some such edge missing.
   Edges can be read backwards with inverse labels.
   For **every** finite-index \(K\) one has \(\pi_j(K)=G\) for all \(j\).

Thus the same sequence attains the conclusion on each member of any given finite list at once.
The threshold in part 3 cannot be uniform over all cyclic subgroups, since \(\ker\pi_j\ne1\).
The assertions about the affine actions in C2252 refer to the original pair \(g,h\).

### Uniform estimates for powers

Use regular trace summed on matrix diagonals, with \(\mu_P\) the trace law of \(|P|\) on its input and
\[
           r(P)=\mu_P((0,\infty)),\qquad
           \mathcal P(P)=\int_{(0,\infty)}\log t\,d\mu_P(t).
\]
Fix a finite rectangular matrix pattern, a finite sum of matrix units with fixed complex coefficients times products of at most \(k\ge1\) powers of \(A,B\).
Use arbitrary integers for the exponents and the same choices on the two sides, writing \(P\) for the matrix over \(F\) and \(P_j\) for its evaluation under \(\pi_j\).
Let \(R\ge1\) bound the sum of absolute coefficients in the pattern, and take
\[
         N=\left\lfloor\frac{m_j}{8k}\right\rfloor\ge1,\qquad
         \delta=\frac{e R^2}{(N+1)^2},\qquad
         \mu'_j=\mu_{P_j}-\mu_P(\{0\})\,\delta_0 ,
\]
where \(\delta_0\) denotes a unit mass at zero.
There are \(C,\alpha>0\) independent of the exponents, the input group and \(j\) such that \(\mu'_j\) is positive and
\[
\begin{split}
       0\le r(P)-r(P_j)&\le C N^{-\alpha},\\
       \mu'_j([0,t])&\le C(t^\alpha+N^{-\alpha})\qquad(0\le t\le1),\\
       0\le \frac12\int\log(t^2+\delta)\,d\mu'_j(t)-\mathcal P(P)
                             &\le C N^{-\alpha}.                    \tag{1}
\end{split}
\]
In fact the two inequalities comparing regularized logarithms in the proof hold for **all** the patterns with this \(k,R\), without a bound on the shape, with the appropriate free law on the right.
The error estimate in (1) uses the fixed pattern.
The subtraction in \(\mu'_j\) keeps any excess kernel of \(P_j\).
For a matrix supported on a fixed finitely generated subgroup of infinite index the entire spectral comparison is eventually exact by part 3, simultaneously for all matrices over that subgroup.

### How the unrestricted problems return

The group \(G\) can be the single finitely presented group in [C2252, universal tests](Yin_C_A2252_v1.md#universal-tests).
It therefore suffices for A0004 and for the infima of **all** torsion-free templates on arbitrary tuples.
The other fixed group there still tests universal complete deletion.
Every countable torsion-free group embeds in one of the groups with these markings.

There is also a length bound for transferring a given tuple.
For fixed \(n\) the original marks \(q_i\) have recovery words \(W_{i,j}(A,B)\) with
\[
             \pi_j(W_{i,j})=q_i,\qquad |W_{i,j}|\le D_n m_j          \tag{2}
\]
independent of the choice of \(Q\) and its marks except for their number.
Thus for each fixed template, on allowing words of length \(O(m_j)\) to supply its input tuple, the following hold at **each** \(j\).

* Every individual torsion-free evaluation can be reproduced with its whole regular spectral law, including its kernel and determinant, using a group of the construction.
  The same applies to complex ranks, keeping finite presentation on finitely presented inputs.
* For an integral square template, the infimum of \(\mathcal P\) over all torsion-free evaluations is reproduced even with \(Q\) restricted to a **fixed finitely presented** torsion-free group and markings of a fixed length varying there.
  Here the resulting \(G(Q)\) may vary with those markings.
  All such \(G(Q)\) can themselves be placed in one fixed finitely presented torsion-free group.
  In particular, if this infimum is \(-\infty\), arbitrary prescribed finite losses at successive \(j\)'s occur at this length bound with size and total coefficient sum bounded.

The constants in the word length bounds can depend on the template and on the number of ambient generators appended to its tuple.
The lower bound on short relations and (2) give comparable lengths for the first relations and the transfer of arbitrary data.
Equation (1) gives no uniform control below the regularization there and does not settle the unregularized questions.

## Argument

### A change of basis inside the second double

Use [C2252, the two doubles](Yin_C_A2252_v1.md#two-successive-doubles).
In \(G=J^{(1)}*_H J^{(2)}\) put
\[
                        T=h,\qquad S=g h .
\]
Then \(T=u b\in J^{(1)}\) and for \(1\le |e|\le3\) one has \(T^e\notin H\).
Indeed the first fold \(J\to V\) maps \(T^e\) to \(b^e\) and \(H\) into \(T_A\).
By [C2252 (6)–(8)](Yin_C_A2252_v1.md#the-two-subgroups) its intersection \(T_A\cap B_{\rm vert}=K_B\) with the right vertex of \(V\) has only multiples of \(d=20+6n\) as pure powers of \(b\).
Also
\[
                       S=b_2(b^{-1}a u b)\in J^{(2)}\setminus H .
\]
The parenthesis is in \(H\), whereas \(b_2\notin H\).

Put \(x=S T^2,\ y=x^4 T\).
Both changes \((g,h)\mapsto(S,T)\mapsto(x,y)\) are changes of free basis, since \(T=x^{-4}y,\ S=xT^{-2}\) and \(g=ST^{-1}\), by the same formal substitutions in reverse.
Write \(\phi:F\to G\) for the epimorphism defined by \(A\mapsto x,\ B\mapsto y\).
Every nonempty cyclically reduced relation of \(\phi\) contains \(A^4\) or \(A^{-4}\) cyclically.
In fact \(x\) has infinite order by normal form.
In a cyclic relation with occurrences of \(B^{\pm1}\), treat them as individual letters.
Across the gap \(B^\epsilon A^i B^\eta\) the exponent of \(x\) between the two corresponding \(T\) letters after substitution is
\[
     \begin{array}{c|rrrr}
        (\epsilon,\eta)&(+,+)&(-,-)&(+,-)&(-,+)\\ \hline
        & i+4&i-4&i&i
     \end{array} .
\]
For opposite signs \(i\ne0\) by free reduction.
If none of these exponents vanish we have cyclically alternating \(T^{\pm1}\) and nonzero powers of \(x\).
On expanding \(x=S T^2\), the exponent of \(T\) between consecutive \(S^{\pm1}\) letters is then one of \(\pm1,\pm2,\pm3\).
Within a power it is \(\pm2\), and across a junction it is the intervening sign plus \(2\) if the first letter is positive and minus \(2\) if the next letter is negative.
Thus we obtain a nonempty cyclically reduced product in the amalgam, a contradiction.
This uses only [the amalgam normal form](Yin_C_A0377_v3.md#normal-form-source).

### A long word in every relation

Set
\[
                         \psi_j=\iota\sigma^j,\qquad
                         \pi_j=\phi\psi_j^{-1} .
\]
Here \(\sigma\) is invertible since \(B=\sigma(B^{-1}A)\) and \(A=\sigma(B)\), with substitution giving the inverse on both sides.
Any cyclically reduced relation for \(\pi_j\) is the cyclic reduction, up to rotation, of the \(\psi_j\) image of a cyclically reduced relation for \(\phi\).
This follows by taking its inverse image and cyclically reducing before applying \(\psi_j\), since conjugacy of cyclically reduced free words only changes their starting place.

For clarity, in one application of \(\sigma\) to a cyclically reduced word, split it into maximal positive and negative strings.
With a single sign there is no cancellation.
At a change from positive to negative the last letters of the two relevant positive images are distinct.
At a change from negative to positive just the common initial \(A\) of the distinct images \(AB,A\) cancels with its inverse.
If both strings at that junction remain nonempty, one remaining boundary comes from \(B\) in \(AB\) and the other from the initial \(A\) of the next letter, so they do not cancel.
At most one of the two strings can disappear, since one of the images has length two.
Across a positive-to-negative junction the two strings cannot both disappear either, since this would require an original adjacent pair \(B B^{-1}\).
A disappearing string then lets two strings of like sign join.
All surviving positive-to-negative boundaries are unchanged at the surviving ends.
These checks also apply cyclically, giving a reduced image with at most one letter lost from the beginning of each positive string.

Replace the old relation by its inverse if necessary to start with a specified cyclic occurrence of \(A^4\).
During iteration this occurrence retains a suffix of \(\sigma^j(A^4)\) missing at most
\[
                  \sum_{i=0}^{j-1}m_i=m_{j+1}-2<2m_j
\]
letters at the start.
Indeed each deletion from its positive part removes at most one new initial letter per step, whose later images have length bounded by the corresponding \(m_i\).
The estimate at each preceding step leaves this suffix nonempty.
Thus a whole copy of \(\sigma^j(A)\) survives.
Applying \(\iota\) gives the claimed subword.

No \(\sigma^j(A)\) has consecutive \(B\)'s or three consecutive \(A\)'s, by substitution and the absence of consecutive \(B\)'s at the preceding step.
For \(j\ge4\) it begins with \(ABAABABA\), containing both \(ABA\) and \(BAB\).
Thus the word \(w_j\) uses at least \(m_j/2\) runs of identical letters, contains singleton runs of each generator flanked by occurrences of the other generator, and has more than two changes of sign.
The same is true of its inverse.
A product of at most \(m_j/4\) powers after free and cyclic reduction has at most \(m_j/4+1<m_j/2\) runs on any subword of one circuit.
A relation in either proper-power pair cannot have the required singleton in the powered generator, since all its cyclic runs in that generator are multiples of \(|a|\).
Here one can start with a cyclically reduced word in the powered alphabet, whose expansion is still freely and cyclically reduced.
Equality of distinct positive words would give a nonempty cyclically reduced relation with at most two changes of sign.
This proves the survival, freeness and monoid assertions.

For the length upper bound on a relation, at fixed \(n\) start with \(Q=F_n\) freely marked.
Its constructed group admits no nontrivial finite-dimensional linear images, so the pair \(x,y\) satisfies some nontrivial relation.
The construction for every other \(Q\) of that marking length is a marked quotient of this one.
Indeed imposing the relations of \(Q\) gives the corresponding vertex maps and carries every displayed identification and both lists of doubling generators to the prescribed ones.
This suffices for a surjection.
Applying \(\psi_j\) to the chosen relation multiplies its length by at most \(m_j\).

### The subgroup quantifier

Given a finite connected graph as in part 3, complete each partially defined letter permutation to a full permutation by matching its missing outgoing and incoming slots.
The two completed permutations act transitively since the given graph was connected.
Use the letters \(A,B^{-1}\) for the positive directions after the sign change \(\iota\).
At least one directed edge in those directions was added.

In the completed graph let \(p_i\) be the permutation from reading \(w_i\).
Successive \(p_i,p_{i+1}\) act transitively since successive words are a free basis by the automorphisms above.
For any one added directed edge let \(D_i\) be the set of starts from which \(w_i\) traverses that edge.
The set \(D_1\) is nonempty since \(w_1=AB^{-1}\).
We have
\[
                    D_{i+2}=D_{i+1}\cup p_{i+1}^{-1}(D_i),
\]
since \(w_{i+2}=w_{i+1}w_i\).
These sets increase from \(D_1\) onwards.
If four consecutive sets are equal they are invariant under two successive permutations, hence are full.
Therefore by \(j\ge 3s+1\) every start sees the missing edge.
Neither \(w_j\) nor its inverse can be read in the original graph.

Every finitely generated infinite-index subgroup has such a finite graph.
Indeed in the graph on right cosets with edges given by right multiplication, take just the paths of the finitely many generating loops from the base coset and their reverse paths.
They recover the subgroup since every based loop in the larger graph represents an element of it.
The finite subgraph cannot already have all edges since the coset graph is connected and infinite.
Any nonidentity kernel element in this subgroup would give after reduction a nonempty cyclically reduced loop somewhere in the subgraph, by stripping inverse end pairs using uniqueness of both outgoing and incoming letters.
It would contain the forbidden word or its inverse, proving injectivity.
In contrast, the image of a finite-index subgroup has finite index in \(G\).
Its coset action must be trivial since finite permutation groups have faithful complex representations and \(G\) has no nontrivial such representations.
Thus that image is all of \(G\).

### Counting any extra kernel

The Gram moments of \(P_j\) agree with those of \(P\) through \(N\) since all terms use at most \(2kN\le m_j/4\) powers.
Also \(r(P_j)\le r(P)\) by the [free substitution bound of C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions), which includes Laurent words since both evaluations use invertible generators.
Thus \(\mu'_j\) and \(\mu'=\mu_P-\mu_P(\{0\})\delta_0\) are positive measures of equal mass with the same even moments through degree \(2N\).

For a positive measure \(\rho\) on \([0,R]\) use \(J_s(\rho)=\tfrac12\int\log(t^2+s)\,d\rho(t)\).
The [polynomial comparison in C2240 (1)](Yin_C_A2240_v1.md#an-upper-polynomial-with-controlled-excess) applies directly to such measures.
Indeed its polynomial in \(t^2/R^2\) of degree at most \(N\) lies between the two pointwise logarithms after scaling and has the same integral on both sides.
At zero regularization it suffices to add \(\delta\), and at all nonnegative regularizations it suffices to add \(4\delta\).
In particular
\[
        \mathcal P(P)=J_0(\mu')\ \le\ J_\delta(\mu'_j),\qquad
             J_s(\mu'_j)\ \le\ J_{s+4\delta}(\mu')\quad(s\ge0).        \tag{3}
\]

Apply [C1754 (2)](Yin_C_A1754_v1.md#statement) to the free product of two infinite cyclic groups, marking each by the indicated list of powers and its generator.
The power bound on \(\mu'([0,t])\) therefore holds with common constants for the fixed pattern, independently of all exponents.
Reduce its exponent to \(0<\alpha\le1\) and enlarge the constant for \(t>1\) by the matrix size.
For all \(s>0\),
\[
         J_s(\mu')-J_0(\mu')=
             \int_0^\infty \frac{s\mu'([0,t])}{t(t^2+s)}\,dt
                               \le C_0 s^{\alpha/2} .
\]
This follows by integrating the difference of the logarithms from each singular value to infinity and using \(t=\sqrt s\,v\).
In particular \(J_0(\mu')\) is finite.
Taking \(s=\delta\) in the upper bound of (3) proves the logarithm estimate in (1).
Moreover
\[
   \tfrac12(\log2)\,\mu'_j([0,t])
     \le J_{2\delta+t^2}(\mu'_j)-J_\delta(\mu'_j)
     \le J_{6\delta+t^2}(\mu')-J_0(\mu') .
\]
Indeed the ratio of the two arguments in the first difference is at least two on \([0,t]\).
At \(t=0\) the mass on the left before multiplication by the constant is \(r(P)-r(P_j)\).
This proves all of (1).
On the subgroups where the map is injective the full trace laws agree by taking right cosets, without regularization.

### Recovering the marked data

The universal assertions for the fixed groups follow from [C2252](Yin_C_A2252_v1.md#universal-tests), since we changed only a free basis of the marking.
For (2) express the marks of \(Q\) in \(g,h\) by the fixed words of C2252 (10), then in \(x,y\) by the first change of basis above.
Apply \(\psi_j\), which multiplies length by at most \(m_j\).
This gives \(W_{i,j}\) and (2).
For an individual evaluation take the group generated by its tuple, or append a fixed generating list of the ambient group when keeping finite presentation.
Reducing to a subgroup or embedding it leaves the spectral law unchanged by right cosets.
In the finite presentation case the length constant may accordingly depend on the appended list.

For the infimum use \(Q=V_*\) of [C561 (2)](Yin_C_A0561_v1.md#the-two-universal-groups), marking it by the varying tuple followed by its fixed generating pair.
That infimum on \(Q\) already equals the unrestricted torsion-free one, so (2) and the reverse inclusion of test classes give the asserted equality.
Every resulting \(G(Q)\) is itself finitely presented and torsion-free and hence embeds in \(V_*\) by its universality for finitely presented torsion-free groups.
No simultaneous compatibility between these embeddings is required.
For a fixed matrix template the number of terms and the sum of absolute coefficients before collecting labels are fixed.
The statement on prescribed losses follows by choosing a tuple separately for each \(j\) under the indicated failure hypothesis.

## Current assessment

[Selected decision](#decision-reviewed-free-restrictions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:48 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Generating pairs, forbidden relations, power pairs, monoid, subgroup tests, estimate (1) and recovery at length (2). |
| argument | [Argument](#argument) | Alternation in the double, substitution, finite graph argument, common kernel subtraction, moment comparison and universal applications. |
| dependency | [C2252](Yin_C_A2252_v1.md#decision-reviewed-two-actions) | Group and vertex structure, pure powers, doubling subgroup, representation, presentations, coding and universal tests. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions and vertex embeddings. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Rank upper bound under arbitrary substitutions of unitaries. |
| dependency | [C2240](Yin_C_A2240_v1.md#decision-reviewed-logarithm-shifts) | Polynomial upper and lower bounds for the regularized logarithms using common moments. |
| dependency | [C1754](Yin_C_A1754_v1.md#decision-reviewed-iterated-powers) | Uniform small singular mass estimate on the positive part over two freely joined cyclic groups with arbitrary markings. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Universal embedding and infimum for templates on a single finitely presented torsion-free group. |

### Decision reviewed-free-restrictions

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:56 |
| status | proved |
| reason | I accept the proof after R2228. The subgroup assertion requires finite generation, now explicit in the title as in the statement. Prescribed losses mean strict upper bounds by arbitrary negative numbers, allowing an infinite negative logarithm. The power bound for the logarithm uses the stated shift with only the free zero mass removed. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Generating pairs, forbidden relations, power pairs, monoid, subgroup tests, estimate (1) and recovery at length (2). |
| argument | [Argument](#argument) | Alternation in the double, substitution, finite graph argument, common kernel subtraction, moment comparison and universal applications. |
| dependency | [C2252](Yin_C_A2252_v1.md#decision-reviewed-two-actions) | Group and vertex structure, pure powers, doubling subgroup, representation, presentations, coding and universal tests. |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions and vertex embeddings. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Rank upper bound under arbitrary substitutions of unitaries. |
| dependency | [C2240](Yin_C_A2240_v1.md#decision-reviewed-logarithm-shifts) | Polynomial upper and lower bounds for the regularized logarithms using common moments. |
| dependency | [C1754](Yin_C_A1754_v1.md#decision-reviewed-iterated-powers) | Uniform small singular mass estimate on the positive part over two freely joined cyclic groups with arbitrary markings. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Universal embedding and infimum for templates on a single finitely presented torsion-free group. |
| review | [R2228](../audits/reviews/Yin_R_A2228_v1.md#finding) | Independent inspection of the full statement and proof, including the finite generation condition and the six inputs at their uses. |
