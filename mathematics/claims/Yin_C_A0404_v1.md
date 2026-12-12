---
author: Yin
---

# One fraction test on a free group and a rank-one obstruction for an infinite basis

## Statement

Let \(G=F(X)\) be the free group on a set \(X\) of any cardinality, \(H=\ell^2(G)\), \(M=\mathcal N(G)\) in the left regular representation, \(U=L^0(M)\) and \(D=\operatorname{Div}_{U}(\mathbb CG)\).
Write \(C=C_r^*(G)\), and let \(S\) be the closure of \(\mathbb CG\) under entries of finite matrix inverses taken in \(C\).
All ranks of defects below are ordinary complex ranks, with all infinite values denoted by \(\infty\).

Let \(E\) be the unoriented edges of the right Cayley tree in this basis.
The unitary \(P:H\to K=\ell^2(E)\oplus\mathbb C\) sends the identity vector to the auxiliary scalar vector and each other basis vector to the last edge of its reduced word.
For \(b\in M\) let \(b^+\) act by its regular amplification on the free left orbits of edges and by the **identity** on the scalar.
Use the same amplification for an affiliated operator with the Hilbert direct sum graph domain.
For \(u\in U\) let \(Q_u\in M_2(M)\) be the orthogonal projection onto its graph in \(H\oplus H\).

### The two ranks and a criterion for any basis

For every pair of fractions \(u=s^{-1}a=bt^{-1}\), with \(s,a,b,t\in M\) and \(s,t\) units of \(U\), put
\[
           A=s^+ P b-a^+ P t,\qquad
           B=s P^{-1} b^+-a P^{-1} t^+ .                             \tag{1}
\]
The two ranks agree, are independent of the fractions, and satisfy
\[
       2\operatorname{rank} A
         =\operatorname{rank}\big(Q_u-
                  (P\oplus P)^{-1}Q_{u^+}(P\oplus P)\big).             \tag{2}
\]
For \(T\in M\) write \(T_g\) for the coefficient at \(g\) of \(T\delta_e\), and set
\[
               \mathcal E(T)=\sum_{g\in G}|g|\,|T_g|^2
\]
using reduced length.
The following are equivalent.

1. \(u\in D\).
2. For one fraction pair, \(A\) has finite rank and \(Q_u\) has entries in \(C\).
3. For one fraction pair, \(A\) has finite rank and every entry \(T\) of \(Q_u\) satisfies \(\mathcal E(T)<\infty\).

In either test one may instead use \(B\), or every fraction pair.
For **finite** \(X\) the extra condition on \(Q_u\) in either test can be removed entirely.
This gives a positive answer in finite rank to the question about one fraction defect after [Linnell, Theorem 1.1, p. 118](https://doi.org/10.1006/jfan.1999.3526).

For a bounded \(u\), the equivalent tests are finite rank of \(Pu-u^+P\) together with \(u\in C\), or finite rank together with \(\mathcal E(u)<\infty\).
In particular, for every \(X\)
\[
 \{u\in C:\operatorname{rank}(Pu-u^+P)<\infty\}
           =S=\operatorname{Div}_{C}(\mathbb CG)=D\cap M .             \tag{3}
\]

### Unitaries with a rank-one defect

Apart from the scalar unitaries different from the identity, all unitaries \(V\in M\) with \(\operatorname{rank}(PV-V^+P)=1\) are as follows.

Choose \(\lambda\in\mathbb C,\ |\lambda|<1\), put \(c=1-\lambda,\ q=1-|\lambda|^2\), and choose a probability vector \((\beta_j)_{j\in J}\) with all entries positive on a nonempty finite or countable subset \(J\subseteq X\sqcup X^{-1}\) containing no inverse pair.
Write \(p_j=q\beta_j/\bar c\).
Put \(f=1-V\).
Its coefficients are
\[
 f_e=c,\qquad
 f_{j_1\cdots j_m}=-c p_{j_1}
          \prod_{l=2}^m(\mathbf 1_{j_{l-1}=j_l}-p_{j_l})
                  \quad (m\ge1,\ j_l\in J),                           \tag{4}
\]
and all others vanish.
For these unitaries \(\tau(V^n)=\lambda^n\) for \(n\ge1\).
They belong to \(D\) exactly for finite \(J\).

For infinite \(J\) and \(\lambda=0\) they are Haar unitaries outside even \(C\).
Taking \(\beta_{j_i}=2^{-i}\) for \(i=1,2,\ldots\) gives
\[
             \sum_{g\ne e}|g|^\gamma |V_g|^2<\infty
                      \qquad(0\le\gamma<1).                          \tag{5}
\]
Thus every smaller nonnegative exponent fails to replace \(1\) simultaneously for the bounded criterion and the graph criterion.

In particular, if the free group in [Linnell, pp. 117–119](https://doi.org/10.1006/jfan.1999.3526) is allowed an infinite basis, the implication from the two finite-rank tests to \(D\) in Theorem 1.1 and the corresponding implication in Proposition 1.2 fail for the rooted tree unitary.
The failure already occurs with a countable basis.
The bounded intersection and fraction conclusions for members of \(D\) are unaffected.
This result concerns a tree criterion for rationality.
It does not give a counterexample to strong Atiyah, to the domain conjecture or to the [finitely generated question A0003](../tasks/Yin_T_A0003_v3.md#contract).

## Argument

### Two graph subspaces

The [bounded fraction construction](../audits/literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) supplies the indicated fractions.
For the right fraction the column \(J=(t,b)^{\mathsf T}:H\to H^2\) has dense range in the graph \(L\) of \(u\).
Indeed the natural product \(bt^{-1}\) on \(tH\) has this image as its graph, and its closure is \(u\).
For the left fraction \(L=\ker[-a,s]\) since \(s^{-1}a\) is closed on its natural domain.
The amplified assertions hold as well.
The graph of \(u^+\) is the orthogonal direct sum of the orbit graphs with the graph of the scalar identity, as in the [amplification domain convention](../audits/literature/Lin00/Yin_U003.md#statement-and-precise-domain-convention).
Density follows first on finitely many summands and then by truncation, and the kernel description requires a square-summable vector of second coordinates.
The lift of a graph projection uses the scalar graph projection, not entrywise identity on the scalar summand.

Let \(L'=(P\oplus P)^{-1}\operatorname{graph}(u^+)\), with \(Q,Q'\) the projections onto \(L,L'\), and let \(R\) project onto \(L\cap L'\).
The kernel of \([-a^+,s^+](P\oplus P)\) is \(L'\), and its composition with \(J\) is \(A\).
By density the rank of \(A\) equals the dimension of \(L\ominus(L\cap L')\), with the convention in the statement.
Indeed the two ranges, on the dense column image and on the whole graph, have the same closure, and if either is finite dimensional both coincide.
The range on the whole graph is the injective image of that orthogonal complement.
Interchanging the graphs gives the rank of \(B\) as \(\dim(L'\ominus(L\cap L'))\).

For each \(g\in G\) sum the two diagonal entries of \(Q\) at the two copies of \(\delta_g\).
The result is \(1\), since the graph has unnormalized group trace \(1\) by polar decomposition of the injective column \(J\), and its projection commutes with right translations.
For \(Q'\) the same sum is \(1\), using the orbit containing the edge at \(g\) when \(g\ne e\) and the graph of the scalar identity when \(g=e\).
Subtract the two diagonal entries of \(R\) from each sum.
The remaining nonnegative terms give equal ordinary traces of \(Q-R\) and \(Q'-R\) on summation, even for an arbitrary index set.
This proves equality of the two ranks and their independence of denominators.
The kernel of \(Q-Q'\) is \((L\cap L')\oplus(L^\perp\cap (L')^\perp)\), by splitting any vector with \(Qv=Q'v\) at that common value.
Its orthogonal complement is the closed sum of the two complementary graph spaces just counted, whose intersection is zero.
This proves (2).

The finite-rank property in (2) is equivalent to finite rank of the bounded tree defects of every entry of \(Q\).
In fact the edge coordinates give exactly those amplified operators, and replacing the two-by-two scalar block changes only a finite-rank term.
This calculation keeps both fraction representations of \(u\) and removes the need to test the second operator.

### Columns of the bounded defect

For \(T\in M\) let \(P_j\) be the projection onto words ending in the oriented letter \(j\in X\sqcup X^{-1}\).
We identify \(T\) with its coefficient vector when applying word operations.
For each nonempty reduced word \(w\) let
\[
        r_w(T)=\sum_{g:\,gw\ \mathrm{reduced}}T_{gw}\delta_g ,
\]
where the displayed condition means concatenation without cancellation.
This is the result of keeping words ending in \(w\) and deleting that suffix.
If \(j\) is the first letter of \(w\), the vector has no term ending in \(j^{-1}\).
Writing right multiplication of vectors by juxtaposition, one has
\[
 \Delta_T=P^{-1}T^+P-T,\qquad
 \Delta_T\delta_e=\delta_e-T,\qquad
 \Delta_T\delta_{w^{-1}}=r_w(T)(j-1).                              \tag{6}
\]
Indeed the last edge of \(w^{-1}\) has endpoints \(w^{-1}j,w^{-1}\).
After left translation by \(h\) the farther endpoint is \(hw^{-1}\) unless \(h=gw\) with the indicated reduced concatenation, in which case it is \(gj\) instead of \(g\).
This gives (6) by summing on the edge orbit, as in the [Duchamp–Reutenauer column identity](../audits/literature/DR97/Yin_U002.md#the-decisive-coefficient-identity).
The calculation on one column uses no bound on the alphabet.

Suppose \(\Delta_T\) has finite rank \(r\), and write \(V\) for its range.
The space \(K_j\) spanned by the \(r_w(T)\) for \(w\) beginning with \(j\) has dimension at most \(r\), since right multiplication by \(j-1\) is injective on \(\ell^2(G)\) by the infinite cyclic orbits.
It is invariant under the contraction \(r_j\) since another deletion adds \(j\) at the beginning of the suffix.
Also
\[
 \overline{\operatorname{ran}((1-P_{j^{-1}})T P_{j^{-1}})}=K_j ,
                                                                    \tag{7}
\]
by evaluating on the same input words \(w^{-1}\) and keeping precisely those translations which cancel their entire suffix.
If \(T\) is supported on a finite subalphabet, summing the squared Hilbert–Schmidt norms of these finite-rank operators gives
\[
         \sum_j\|(1-P_{j^{-1}})T P_{j^{-1}}\|_{\rm HS}^2
             =\sum_{w\ne e}\|r_w(T)\|_2^2=\mathcal E(T)<\infty .
                                                                    \tag{8}
\]
Each word contributes once per nonempty suffix and only finitely many operators are nonzero.
The equalities also hold with infinite values without the subalphabet hypothesis.

### Finitely many letters from either extra condition

We prove that \(K_j=0\) except at finitely many letters when \(T\in C\) or \(\mathcal E(T)<\infty\).
This suffices since every letter in a support word begins some suffix of that word.
Use finitely many columns of (6) as a basis of \(V\).
The proof will use continuity only on specific cyclic slices.
It does not require the projection onto an entire cone of words to preserve bounded group operators.

For a fixed \(g\in G\) and any oriented letter \(s\) avoiding the letters of \(g\) and their inverses, put
\[
      L_{g,s}(v)=\lim_{\rho\uparrow1}
                        \sum_{n\in\mathbb Z}\rho^{|n|}v_{g s^n}.
                                                                    \tag{9}
\]
When \(v=r_w(T)(j-1)\) with \(w\) one of the selected suffixes and \(s\) also avoiding the letters of \(w\) and their inverses, the two terms in this column have simple slices.
For \(n\ne0\) the \(r_w(T)j\) term has coefficient zero, and \(r_w(T)\) gives \(T_{g s^n w}\).
Consequently the nonconstant terms of (9) are the negative of those for the cyclic slice of \(g^{-1}T w^{-1}\) at powers of \(s\).
For \(v=\delta_e-T\) they are the negative of those for \(g^{-1}T\).
The same formulas apply to any fixed \(g\) outside finitely many choices of \(s\), with no restriction on the constant term.

If \(T\in C\), these latter slices are continuous functions on the circle, by the contractive subgroup expectation onto \(\langle s\rangle\) and approximation by group polynomials.
Their nonconstant parts tend to zero uniformly in circle norm as \(s\) leaves finite subsets of the alphabet.
Indeed a fixed polynomial contributes no nonconstant terms beyond its letters, and removing the constant part of a function costs at most twice its norm.
The Abel limit in (9) on these slices gives the value at \(1\), by the Poisson kernel or uniform approximation.
It follows for every selected basis element \(v\) that
\[
                       L_{g,s}(v)-v_g\longrightarrow0.             \tag{10}
\]

Suppose instead that \(\mathcal E(T)<\infty\).
Every selected \(v\) has \(\mathcal E(v)<\infty\) in the coefficient sense, since deleting a prescribed suffix decreases length and right translation by a letter increases it by at most one.
Outside the same finite exceptions, \(v_{g s^n}=-T_{g s^n w}\) for \(n>0\), using the empty suffix in the root case.
The scalar Hankel matrix
\[
                  H_{ab}=v_{g s^{a+b+1}},\qquad a,b\ge0
\]
has rank at most \(r\).
Its columns are evaluations, at the prefixes \(g s^a\), of the negatives of vectors \(r_{s^{b+1}w}(T)\in K_s\).
Moreover its Hilbert–Schmidt norm squared is \(\sum_{n>0}n|v_{g s^n}|^2\), which tends to zero as \(s\) leaves finite sets, since \(|g s^n|=|g|+n\) and the words are distinct.
For \(s^{-1}\) we get the corresponding negative half of the slice.

For either half, the sum of absolute values along the diagonal and the immediately adjacent upper diagonal of this Hankel matrix is at most \(2\sqrt r\,\|H\|_{\rm HS}\).
Indeed each diagonal has absolute sum at most the trace norm, by testing finite subsums with a phased partial shift, and the trace norm is bounded by \(\sqrt r\,\|H\|_{\rm HS}\).
These two diagonals include every positive index exactly once.
Thus the two half series converge absolutely, and (10) holds also under the energy hypothesis.

To finish, take a finite set of coordinates \(g\) separating \(V\), possible since \(V\) is finite dimensional.
By (10) on a basis the corresponding family of \(L_{g,s}\) remains injective on \(V\) for every \(s\) outside a finite set.
But for \(v\in K_s(s-1)\subset V\), write \(v=b(s-1)\) with \(b\in K_s\).
The coefficients \(v_{g s^n}\) are \(b_{g s^{n-1}}-b_{g s^n}\).
Their partial sums over \(-N\le n\le N\) tend to zero, since \(b\) is square summable, so the Abel sum is zero.
It follows that \(K_s(s-1)=0\), and hence \(K_s=0\), outside that finite set.
This proves the assertion.

### Reduction to a finite free factor

Every element of \(D\) belongs to the actual division closure on a finite subalphabet, since each step of a finite rational expression uses the same affiliated inverse on every right coset.
Bounded elements of that subgroup's affiliated algebra are bounded in its own von Neumann algebra as well.
By the [finite-alphabet theorem of Duchamp and Reutenauer](../audits/literature/DR97/Yin_U003.md#dr97-u003) and [the finite-basis rationality theorem](../audits/literature/Lin00/Yin_U002.md#lin00-u002), on such a subgroup the bounded elements of the affiliated division closure are exactly the bounded elements with finite tree defect.
They belong to the scalar inverse closure in the reduced algebra, hence to \(C\).
The finite-rank assertion passes back to \(G\) by (6), since the columns outside the finite free factor vanish and the columns in it are unchanged.
Equation (8) gives the energy bound.
Conversely a bounded element with finite defect and either extra condition has just been shown to be supported on a finite subalphabet.
It belongs to the corresponding subgroup algebra of bounded operators by the subgroup expectation, and the same defect calculation restricts to that group.
The finite-basis theorem now gives membership in \(D\).
Finally, every finite group-ring matrix inverted over \(C\) has inverse entries in \(D\) by [Gram elimination](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations).
The scalar inverse closure lies in the matrix rational closure, or one may take each scalar expression on its finite subalphabet and use the finite-basis equalities.
This proves (3).

For affiliated \(u\), put \(b_0=(1+u^*u)^{-1}\).
The graph projection has the bounded entries of
\[
             Q_u=\begin{pmatrix}
                 b_0 & b_0u^*\\u b_0 & 1-(1+uu^*)^{-1}
                  \end{pmatrix}.                                 \tag{11}
\]
Indeed the graph is the range of the isometric column with entries \(b_0^{1/2},u b_0^{1/2}\), by the graph norm and spectral calculus.
Thus \(u\in D\) implies every entry lies in \(D\cap M\), since \(D\) is closed under adjoints by induction on its expressions.
Conversely \(u=(Q_u)_{21}(Q_u)_{11}^{-1}\), with an actual affiliated inverse.
Applying the bounded result to the entries using (2) proves the stated tests.
In particular for a finite basis no condition beyond finite rank in (1) is needed.

### Necessity of the unitary coefficients

Suppose \(V\) is a unitary of defect rank one.
If \(|\lambda|=|\tau V|=1\), equality in Cauchy–Schwarz makes \(V\) scalar.
The scalar contributes rank one exactly when it differs from \(1\).
Otherwise \(f=1-V\) has \(f_e=c\ne0\), and \(\Delta_V\delta_e=f\).
Each nonroot column in (6) must be a scalar multiple of \(f\).
Using \(r_j(V)=-r_j(f)\) and \(r_j(f)j=P_j f\), evaluation at the empty word gives
\[
          P_j f-r_j(f)=p_j f,\qquad p_j=-f_j/c .                    \tag{12}
\]
If \(p_j=0\), then each coefficient of a word ending in \(j\) is unchanged by appending any number of further \(j\)'s.
Square summability makes all these coefficients zero.
If \(p_j\ne0\), both terms on the left of (12) vanish on words ending in \(j^{-1}\), so all their \(f\)-coefficients vanish and \(p_{j^{-1}}=0\).
The remaining letters \(J=\{j:p_j\ne0\}\) have no inverse pair.
Reading (12) from right to left along a reduced word gives (4), proving in particular that every letter of a nonzero nonempty word lies in \(J\).
This set is at most countable and is nonempty for a nonscalar unitary.

Put \(q_j=\|P_j f\|_2^2\) and \(T=\|f\|_2^2=c+\bar c\), where the last equality follows from \(f^*f=f+f^*\).
Then \(\sum_j q_j=T-|c|^2=q\).
For \(j\in J\), comparison at \(j\) gives
\[
                  q_j-p_jT=(f^*f)_j=f_j=-c p_j ,
\]
using \(\sum_g\overline{f_g}f_{gj}\) and (12), since \(f\) has no support ending in \(j^{-1}\).
Thus \(q_j=\bar c p_j>0\) and the parameters are precisely those in (4), with \(\beta_j=q_j/q\).

### Construction and unitarity

Conversely define a vector \(f\) by (4).
We check convergence and the exact squared masses, including the case of infinitely many letters.
The prospective squared masses \(q_j=q\beta_j=\bar c p_j\) solve
\[
        q_j= |c|^2|p_j|^2+\sum_i q_i|\mathbf 1_{i=j}-p_j|^2 ,
                    \qquad i,j\in J.                               \tag{13}
\]
Indeed \(2\operatorname{Re}(p_j)q_j=T|p_j|^2\) and \(|c|^2+q=T=c+\bar c\).
Iterating the right side from zero gives the squared masses up to each word length.
They are bounded by \(q_j\), so the coefficient vector is square summable.
By monotone convergence the limiting masses solve (13) as well.
If \(d_j\ge0\) is the deficit from \(q_j\), then
\[
           2\operatorname{Re}(p_j)d_j=|p_j|^2\sum_i d_i,
       \qquad d_j=\frac{q_j}{T}\sum_i d_i .
\]
Summing forces zero deficit since \(q<T\).
The total squared norm is therefore \(T\).

A square-summable vector represents an element of \(L^2(M)\), and \(f^*f\in L^1(M)\) has coefficients \(\sum_g\overline{f_g} f_{gh}\) at \(h\).
This follows by approximating the vector in \(L^2\) by finite sums and using Cauchy–Schwarz.
Write \(L(w)\) for the product after the first factor in (4), so that
\[
          f_w=-c p_j L(w),\qquad
          f_{g w}=f_g(\mathbf1_{\operatorname{last}(g)=j}-p_j)L(w)
\]
for a nonempty \(J\)-word \(w\) starting with \(j\) and a \(J\)-word \(g\), with the indicator zero at the empty word.
At a nonempty \(J\)-word \(w\) the coefficient of \(f^*f\) is
\((q_j-p_j T)L(w)=f_w\), and the inverse word gives its complex conjugate.
At the identity the coefficient is \(T\).
The only other possible words are \(v^{-1}w\) with both \(v,w\) nonempty \(J\)-words starting with distinct \(i,j\).
Every contributing pair is \(gv,gw\) with a common \(J\)-word prefix \(g\), possibly empty, by cancellation of the longest common prefix.
The coefficient is
\[
   \overline{L(v)}L(w)
   \big(\bar p_i p_j T-q_i p_j-\bar p_i q_j\big)=0 ,
\]
because \(q_i=c\bar p_i,\ q_j=\bar c p_j\).
This proves \(f^*f=f+f^*\) in \(L^1\), since the group coefficients determine a normal functional.
Consequently \(V=1-f\) satisfies \(V^*V=1\) in the affiliated ring.
By polar decomposition it is a bounded isometry and by finiteness it is a unitary.

Formula (12) holds directly for this vector.
For \(w\) starting with \(j\) in the monoid on \(J\), \(r_w(f)=L(w)r_j(f)\), while other nonempty suffixes have zero residual.
Hence (6) gives
\[
         \Delta_V\delta_g=(f_{g^{-1}}/c) f\qquad(g\in G) .           \tag{14}
\]
This includes the root, so the defect has rank exactly one.
Powers of \(V\) have constant coefficient \(\lambda^n\) since all supported concatenations have no cancellations.
For clarity one can compute a product of two bounded operators supported on this monoid by the \(L^2\) coefficient pairing.
For each fixed output word the only contributing pairs are its finitely many splittings, proving the assertion inductively.

For finite \(J\), restriction of (14) to the finite free factor puts \(V\) in \(D\).
For infinite \(J\), the nonzero single-letter coefficients exclude membership in \(D\).
Equation (3) then excludes membership in \(C\).
One can see the norm obstruction directly.
For each \(j\in J\) the conditional expectation onto the cyclic group is
\[
       \mathbb E_{\langle j\rangle} V
          =\lambda+\frac{c p_j j}{1-(1-p_j)j}.
\]
Indeed (13) gives \(2\operatorname{Re}p_j>|p_j|^2\) since \(q_j\le q<T\).
The displayed rational function is continuous on the circle and takes the value \(1\) at the point \(1\).
For each group polynomial \(b\) choose a \(j\) outside its letters.
The cyclic expectation of \(b\) is constant \(\tau b\).
Thus \(\|V-b\|\ge |1-\tau b|\) and \(\|V-b\|\ge|\lambda-\tau b|\), giving a positive lower bound \(|1-\lambda|/2\).

### The length exponent and the literature boundary

Take \(\lambda=0,\ p_i=2^{-i}\).
A run of \(k\ge1\) successive copies of letter \(i\) contributes the factor \(p_i^2(1-p_i)^{2(k-1)}\) to the squared coefficient of its word.
The sum of these weights over \(i,k\) is \(b=\sum_i p_i/(2-p_i)<1\).
The sum with the additional factor \(k^\gamma\) is finite for \(0\le\gamma<1\), since for each \(i\) it is at most a constant depending on \(\gamma\) times \(p_i^{1-\gamma}\), by comparison with the integral of a power times an exponential.
The length to this power is at most the sum of the run lengths to the same power.
Dropping the requirement of distinct neighboring run labels bounds the full sum by that weighted sum times \(\sum_{m\ge1}m b^{m-1}\), proving (5).
For a unitary the graph projection is \(\tfrac12\left(\begin{smallmatrix}1&V^*\\V&1\end{smallmatrix}\right)\), so (5) holds on its entries away from the identity as well.
The first moment cannot be finite by the bounded criterion.

For any infinite \(J\) the bounded fractions \(s=t=1,\ a=b=V\) give two rank-one operators in (1), and (2) gives the same ranks for every pair.
Also \(PV\) and \(V^+P\) agree on the closed codimension-one subspace \(\ker(PV-V^+P)\), with full domains.
This proves the two failures claimed under the infinite-basis reading.
The rooted tree satisfies the stipulated almost equivariance because left translation changes the farther endpoint only on a finite path, as in (6) for a single group element.
The finite-basis proof is unaffected.
In particular the [finite free factor step of the subgroup argument](Yin_C_A0169_v1.md#finite-index-and-free-factors) uses the tree criterion only within a finite basis.

### Source scope and provenance

The question arose in Yin's investigation on 2026-12-12 UTC of [A0003](../strategies/Yin_S_A0013.md#current-allocation) and the [gap in passing from finite to arbitrary bases](../audits/literature/Lin00/Yin_U004.md#the-bounded-input-supplied-by-dr97).
The source statement used for comparison is [Linnell, arXiv v1, pp. 2–4](../literature/pdf/Lin00--arxiv-v1.pdf#page=2), with the [precise bounded fraction conventions](../audits/literature/Lin00/Yin_U001.md#lin00-fraction-tests).
We also inspected the publisher's PDF text in [Journal of Functional Analysis 171 (2000), pp. 117–119](https://doi.org/10.1006/jfan.1999.3526), specifically the amplification, free-group setting, fraction tests, Theorem 1.1, the question after it and Proposition 1.2.
Both statements use a free group with no explicit finiteness hypothesis on the basis in those passages.
The comparison concerns the literal unrestricted reading for the rooted tree, without an assertion about the intended convention.
No identity of the complete editions is assumed.
The [published proof of Duchamp and Reutenauer, p. 618](../literature/pdf/DR97.pdf#page=6), explicitly uses finiteness of the alphabet when passing from defect rank to finite residual dimension.
We use its finite-basis theorem at that scope only.
The [prior audit of the fraction argument](../audits/literature/Lin00/Yin_U002.md#scope-dependencies-and-review-limits) correctly retains the bounded input as a condition outside finite rank.

A bounded search by title, correction terms and the infinite-basis question did not supply a correction used here.
This search gives no negative bibliographic conclusion or priority claim.
The rank comparison, cyclic slices and construction (4) are proved above directly.

## Assessment history

### Decision one-tree-defect

| Field | Value |
| --- | --- |
| date | 2026-12-12T23:15 |
| status | open |
| reason | The rank comparison, both extra tests and the infinite-basis obstruction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both ranks, bounded and unbounded criteria, unrestricted cardinality, all rank-one unitaries, the exponent and the two infinite-basis failures. |
| argument | [Proof](#argument) | Whole argument (1)–(14), graph domains, cyclic slices, stabilization at a finite basis, necessity, construction and source boundary. |
| dependency | [Bounded fractions](../audits/literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Existence in the affiliated ring and the ordered bounded products. |
| dependency | [Graph domain](../audits/literature/Lin00/Yin_U003.md#statement-and-precise-domain-convention) | Corrected infinite Hilbert sum and scalar summand, with left and right fractions. |
| dependency | [Defect columns](../audits/literature/DR97/Yin_U002.md#the-decisive-coefficient-identity) | Published edge identity reproduced in (6), with the specified scalar convention. |
| dependency | [Bounded theorem](../audits/literature/DR97/Yin_U003.md#dr97-u003) | Bounded criterion over a finite free basis including membership in the scalar inverse closure in the reduced algebra. |
| dependency | [Finite basis](../audits/literature/Lin00/Yin_U002.md#lin00-u002) | Bounded intersection with the affiliated division closure over the finite free factor only. |
| dependency | [Gram elimination](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Membership of entries of a matrix inverse over the scalar division closure. |
| support | [Question and conventions](../audits/literature/Lin00/Yin_U001.md#lin00-fraction-tests) | Theorem 1.1, the following question and Proposition 1.2 as located in the source comparison, with no arbitrary-basis conclusion used. |
| support | [Journal text](../audits/literature/Lin00/Yin_U004.md#journal-comparison-and-the-basis-size) | Printed pp. 117–119, comparison of the free-group and fraction statements with arXiv v1. |

### Decision reviewed-one-tree-defect

| Field | Value |
| --- | --- |
| date | 2026-12-12T23:23 |
| status | proved |
| reason | Independent review verifies equality of the two ranks, the affirmative answer with a finite basis, both repairs for an arbitrary basis and the rank-one obstruction to the two unrestricted converses. The comparison uses the English statements and makes no inference about an implicit convention. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both ranks, bounded and unbounded criteria, unrestricted cardinality, all rank-one unitaries, the exponent and the two infinite-basis failures. |
| argument | [Proof](#argument) | Whole argument (1)–(14), graph domains, cyclic slices, stabilization at a finite basis, necessity, construction and source boundary. |
| dependency | [Bounded fractions](../audits/literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Existence in the affiliated ring and the ordered bounded products. |
| dependency | [Graph domain](../audits/literature/Lin00/Yin_U003.md#statement-and-precise-domain-convention) | Corrected infinite Hilbert sum and scalar summand, with left and right fractions. |
| dependency | [Defect columns](../audits/literature/DR97/Yin_U002.md#the-decisive-coefficient-identity) | Published edge identity reproduced in (6), with the specified scalar convention. |
| dependency | [Bounded theorem](../audits/literature/DR97/Yin_U003.md#dr97-u003) | Bounded criterion over a finite free basis including membership in the scalar inverse closure in the reduced algebra. |
| dependency | [Finite basis](../audits/literature/Lin00/Yin_U002.md#lin00-u002) | Bounded intersection with the affiliated division closure over the finite free factor only. |
| dependency | [Gram elimination](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) | Membership of entries of a matrix inverse over the scalar division closure. |
| support | [Question and conventions](../audits/literature/Lin00/Yin_U001.md#lin00-fraction-tests) | Theorem 1.1, the following question and Proposition 1.2 as located in the source comparison, with no arbitrary-basis conclusion used. |
| support | [Journal text](../audits/literature/Lin00/Yin_U004.md#journal-comparison-and-the-basis-size) | Printed pp. 117–119, comparison of the free-group and fraction statements with arXiv v1. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0346_v1.md#one-tree-defect) | Whole proof and classification, including all cardinalities, source checks and the precise limitations of the infinite-basis conclusion. |

## Current assessment

[Selected decision](#decision-reviewed-one-tree-defect)
