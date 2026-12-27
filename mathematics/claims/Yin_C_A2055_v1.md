---
author: Yin
---
# Reversing two abelian factors on one row

A delegated researcher for Yin obtained this argument on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions).
The product obstruction is [C2052 (1)–(2)](Yin_C_A2052_v1.md#statement).
A single row of the reversed product has a density bound on every full lattice.
This suffices to remove the extra product assumption in C2052 for two abelian subgroups if one has rank at most one.
For two abelian groups of arbitrary ranks a failure of the lift would require infinitely many elements of one factor to conjugate the same infinite abelian subgroup into a single abelian subgroup.
The argument leaves open a rectangle with arbitrary sparse sides under just the group hypotheses.

## Statement

In [C2052](Yin_C_A2052_v1.md#statement) suppose that at most two of the quotient subgroups are infinite.
If two are infinite, suppose they are abelian and either one has rank one or every infinite abelian subgroup of \(Q\) is contained in an almost malnormal virtually abelian subgroup.
Here almost malnormal means that the subgroup meets each of its conjugates by elements outside itself in a finite group.
Then **all conclusions of C2052 hold without the exclusion of (2) there**.
In particular the kernel has integral dimension with the summed regular trace, still assuming the Fourier support condition and the intersection condition there.

The following density assertion is independent of the kernel projection.
The estimate (6) on exponentials, the [alternatives for a finite list](#consequences-for-a-finite-list) and the [restrictions on repeated differences](#repeated-differences-in-a-rectangle) are given with their precise scopes in the proof.

### A bound on one row

Let \(A,B\) be finitely generated abelian subgroups of a group \(Q\).
Assume
\[
  |A\cap gBg^{-1}|<\infty\quad(g\in Q),\qquad
  |D\cap gDg^{-1}|<\infty\quad(D=A,B,\ g\notin D).
                                                               \tag{1}
\]
Fix \(x\in A\setminus B\) and put
\[
                         F_x=\{y\in B:xy\in BA\}.
\]
Let \(L\le B\) be any free abelian subgroup of finite index and positive rank \(r\).
Fix a basis to identify \(L\) with \(\mathbb Z^r\) and let \(W_N\) be the box \(\{0,\ldots,N-1\}^r\) in these coordinates.
Then
\[
             \limsup_{N\to\infty}\ \sup_{y\in B}
                 \frac{|F_x\cap yW_N|}{N^r}\le \frac23.          \tag{2}
\]
In particular a rectangle \(EF\subset BA\) with infinite \(E\subset A\) cannot have \(F\) of upper density greater than \(2/3\) in this sense even on one such lattice.
Indeed \(E\) contains some \(x\notin B\) by (1).
If both sides are infinite, the other side has the same restriction by inversion.
There is no assertion of a bound on the size of a finite box independent of \(x\).

## Argument

### Mixed commutators

Use \([g,h]=ghg^{-1}h^{-1}\).
We use the local calculation in [C1298](Yin_C_A1298_v1.md#a-finite-obstruction-to-two-abelian-factors), adapted there from [Sharifi's proof of Itô's theorem](../audits/literature/Sha24/readme.md#yin).
More generally, for \(x,x'\in A,\, y,z\in B\) such that \(x'y,xz\in BA\), the commutators
\[
                          C_x(y)=[x^{-1},y],\qquad C_{x'}(z)=[(x')^{-1},z]
\]
commute.
Indeed put \(h=x^{-1},\,u=(x')^{-1},\,k=y,\,v=z\).
Write \(u^{-1}k=v_1u_1\) and \(v^{-1}h=u_2v_2\) with \(u_i\in A,\ v_i\in B\), using \(x'y\in BA\) and \((xz)^{-1}\in AB\).
Then \(u^{-1}[h,k]u=[h,v_1]\) since \(u,u_1\) commute with \(h\).
Likewise \(v^{-1}[h,k]v=[u_2,k]\) since \(v,v_2\) commute with \(k\).
Conjugating in either order gives \([u_2,v_1]\), by the same two identities with \(k\) replaced by \(v_1\) or \(h\) by \(u_2\).
Consequently \([h,k]\) commutes with \(uv(vu)^{-1}=[u,v]\).

In particular for the fixed \(x\), all the \(C(y)=C_x(y)\), \(y\in F_x\), commute.
Suppose (2) fails.
For each fixed \(s,t\in L\) some \(y,ys,yt\) all lie in \(F_x\).
Indeed the three translates of a large box by \(1,s,t\) differ by \(O_{s,t}(N^{r-1})\) points, and the sum of the three missing proportions is less than one along a subsequence.
Since \(C(ys)=C(y)yC(s)y^{-1}\), simultaneous conjugation of the two quotients \(C(y)^{-1}C(ys)\) and \(C(y)^{-1}C(yt)\) gives commutation of \(C(s),C(t)\).
The subgroup they generate as \(s,t\) vary is abelian and normalized by \(L\) by the same product identity.
Together with \(L\) it generates \(\langle L,x^{-1}Lx\rangle\), whose quotient by it is abelian.
Conjugating by \(x\) proves that
\[
                     H=\langle L,V\rangle,\qquad V=xLx^{-1}
                                                               \tag{3}
\]
is metabelian.

### A field detecting the two subgroups

Write \(M=[H,H]\) additively and use the conjugation action of \(R=\mathbb Z[H/M]\) on \(M\).
The module is finitely generated since the commutators of a finite generating set normally generate \(M\).
It is infinite.
Otherwise for \(v\ne e\) in \(V\) and \(b\ne e\) in \(L\) two of the elements \(v b^n v^{-1} b^{-n}\), \(n\ge1\), would agree.
Then \(v\) commutes with a nonzero power of \(b\), giving \(v\in B\) by (1).
This contradicts \(B\cap xBx^{-1}\) finite and \(V\) torsion-free.

For every conjugate \(D\) in \(Q\) of \(A\) or \(B\), the intersection \(M\cap D\) is finite.
Otherwise the abelian group \(M\) centralizes an infinite subgroup of \(D\), so \(M\subseteq D\) by (1).
Normality of \(M\) in \(H\) then forces \(H\subseteq D\).
This is impossible since \(H\) contains the infinite groups \(L,V\), while a conjugate of \(A\) meets \(B\) only in a finite group and a conjugate of \(B\) containing \(L\) must be \(B\) itself.

Let \(S\) consist of all finite products of \(\bar g-1\in R\) for \(g\in H\) of infinite order lying in one of these conjugates \(D\), where the bar denotes the image in \(H/M\).
Each factor has finite kernel on \(M\).
In fact an element fixed by \(g\) belongs to \(D\) by (1) applied to \(\langle g\rangle\).
A product also has finite kernel by taking preimages of finite sets.
Thus \(S^{-1}M\ne0\), since otherwise a single product would kill a finite list of module generators and hence all of \(M\).

Take a simple quotient of the nonzero finitely generated module \(S^{-1}M\) over \(S^{-1}R\).
A maximal proper submodule exists since a chain of proper submodules cannot cover a finite generating set.
A nonzero element of the simple quotient generates it, so it identifies as a module with a residue field \(K\) of this commutative ring.
This supplies a character \(\sigma:H\to K^\times\) and a nonzero additive map \(f:M\to K\) with
\[
             f(gmg^{-1})=\sigma(g) f(m),\qquad
             \sigma(g)\ne 1\quad\text{for all the }g\text{ used in }S.
\]
The restriction to \(M\) is nonzero because its image generates after localization.
Every such \(g\) has \(\sigma(g)\) of infinite order, by applying the condition to its powers.

Fix \(b\ne e\) in \(L\).
The maps \(z\mapsto \sigma(g)z+f([g,b])\) define an affine action of \(H\) on \(K\), by the identity \([gh,b]=g[h,b]g^{-1}[g,b]\).
On \(M\) the translation term is \((1-\sigma(b))f(m)\), nonzero for some \(m\).
The subgroup \(L\) fixes zero.
Every nonidentity element of \(V\) has a unique fixed point, shared by all of \(V\) since \(V\) is abelian.
It differs from zero since otherwise (3) would fix zero.
Rescale the coordinate so that \(V\) fixes one.

### Restricting the possible columns

Fix any one coset \(y_* L\) in \(B\).
For \(y\in F_x\cap y_*L\) choose a factorization \(xy=b_y a_y\) in \(BA\).
Partition by the cosets of \(b_y\) modulo \(L\) and of \(a_y\) modulo a fixed torsion-free subgroup of finite index in \(A\).
In each nonempty class take a base column \(y_0\).
For every other column in the class,
\[
   x y y_0^{-1}x^{-1}=c_y d_y,\qquad
   c_y=b_y b_{y_0}^{-1}\in L,\qquad
   d_y=b_{y_0}a_y a_{y_0}^{-1}b_{y_0}^{-1}\in H\cap b_{y_0}A b_{y_0}^{-1}.
                                                               \tag{4}
\]
Here \(c_y\ne e\), since \(b_y=b_{y_0}\) would imply \(y_0^{-1}y\in A\cap L=\{e\}\).
Also \(d_y\ne e\), since otherwise the nonidentity left side belongs to \(V\cap L=\{e\}\).
By our partition all these \(d_y\) have infinite order.
Thus their affine maps have a common fixed point \(u\) by commutation, whenever the class has at least two columns.

Put \(t_y=\sigma(x y y_0^{-1}x^{-1})\) and \(s_y=\sigma(c_y)\).
The translation terms on the two sides of (4) yield
\[
                          1-t_y=(s_y-t_y)u.
\]
As \(t_y,s_y\ne1\), we have \(u\ne0,1\).
Consequently
\[
                  s_y=u^{-1}+(1-u^{-1})t_y\in\Lambda=\sigma(L).     \tag{5}
\]
Along a line in \(y_*L\) in the first basis direction \(b_1\), parametrized by integral \(n\), the right side is of the form \(\lambda\alpha^n+\mu\) with \(\lambda,\mu\ne0\) and \(\alpha=\sigma(x b_1 x^{-1})\) of infinite order.
Only the factor in \(\lambda\) coming from the choice of line varies within the class.
All coefficients lie in the same finitely generated subfield of \(K\), since \(H\) is finitely generated and there are finitely many classes.
The next estimate shows that (5) holds on \(o(N)\) terms of any interval of length \(N\), uniformly over these lines.
Summing on the \(N^{r-1}\) lines and over the finitely many classes, including their single base columns, gives density zero, a contradiction.
This proves (2).

### An elementary estimate for one exponential

Let \(\Lambda\) be a finitely generated subgroup of the multiplicative group of any field and let \(\alpha\) have infinite order in that field.
Then
\[
  \sup_{\lambda,\mu\in\Lambda,\ k\in\mathbb Z}
       |\{k\le n<k+N:\lambda\alpha^n+\mu\in\Lambda\}|=o(N).          \tag{6}
\]
In (5) first enlarge the group by the finite list of nonzero constants \(u^{-1},1-u^{-1}\) and by \(\sigma(H)\), so the varying coefficients also belong to it.
The estimate addresses density and does not require finiteness of the set of solutions.

To see (6), we may specialize the given generators, their inverses and \(\alpha^{\pm1}\) into a finite extension \(E\) of \(\mathbb Q\) or \(\mathbb F_p(t)\), keeping \(\alpha\) of infinite order.
Indeed start with the field generated by this finite list and take a transcendence basis over the prime field, including \(\alpha\) if transcendental.
The extension over the resulting rational function field is finite.
In one vector space basis take the matrices of multiplication by the listed elements.
They have entries rational in the basis parameters.
In characteristic zero specialize the parameters to rational numbers avoiding the finitely many denominators, taking the parameter for \(\alpha\), when present, greater than one.
In characteristic \(p\), \(\alpha\) must be transcendental, so leave that parameter as \(t\), and choose the other values in \(\mathbb F_p(t)\) avoiding the denominators.
Such choices exist by successively avoiding the roots of nonzero polynomials over infinite fields.
All ring relations survive in the commuting matrices, including inverse identities.
Pass to a field quotient of their unital algebra over the base field, which is finite dimensional.
If \(\alpha\) was algebraic in characteristic zero its image still satisfies the same irreducible polynomial and hence cannot be a root of unity.
Every solution survives this specialization, with the same indices and with the coefficients in the image of the chosen group.

For clarity there is a finite list \(\mathcal V\) of absolute values on \(E\) for which
\[
            \{w\in\Lambda: |w|_v\le C_v\ (v\in\mathcal V)\}
                         \quad\text{is finite}                       \tag{7}
\]
for any fixed finite bounds.
Use multiplication matrices over the base field in a fixed basis of \(E\).
For the generators and their inverses keep all primes occurring in denominators, taking irreducible polynomial primes over \(\mathbb F_p[t]\) in the function field case.
Include the infinite place as well, given over \(\mathbb F_p(t)\) by the degree of the denominator minus the degree of the numerator as valuation.
For each nonarchimedean place in the list extend the valuation to a finite normal extension containing all conjugates of \(E\) by [the finite extension valuation result](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation), and take the corresponding absolute value along each embedding of \(E\) over the base field.
At the archimedean place take all complex embeddings.
The coefficients of the characteristic polynomial of multiplication by \(w\) are integral outside the retained places since the matrices there are integral under products.
They are bounded at the retained places by the bounds on the conjugates, counting any repeated roots with multiplicity.
Indeed this characteristic polynomial is a power of the minimal polynomial, by taking a basis over the field generated by \(w\).
There are only finitely many possible coefficients since the finite denominators divide one fixed denominator and the ordinary magnitude or degree at infinity bounds the numerator.
This proves (7) by taking the finitely many roots.

Write \(w_n=\lambda\alpha^n+\mu\).
For any fixed \(D\ge1\) and each \(v\in\mathcal V\), choose \(0<\epsilon_v<1/2\) so small that
\[
         4\epsilon_v<\min_{1\le j\le D}|1-\alpha^j|_v .
\]
Call an index bad at \(v\) if
\[
              |w_n|_v<\epsilon_v\max(|\lambda\alpha^n|_v,|\mu|_v).
\]
At a bad index the two magnitudes in the maximum are each at least \((1-\epsilon_v)\) times the maximum.
Thus for two bad indices \(n,n+j\) the quantities \(\lambda\alpha^n,\lambda\alpha^{n+j}\) each differ from \(-\mu\) by less than \(\epsilon_v|\mu|_v/(1-\epsilon_v)\).
Also \(|\lambda\alpha^n|_v\ge(1-\epsilon_v)|\mu|_v\).
Taking \(\epsilon_v\) still smaller so that \(2/(1-\epsilon_v)^2\le4\), subtraction precludes \(1\le j\le D\).
The bad indices at this place therefore have gaps greater than \(D\).

If \(n,n+j\) are both good at every place and both yield members of \(\Lambda\), with \(1\le j\le D\), then
\[
               |w_{n+j}/w_n|_v\le
                        2\epsilon_v^{-1}\max(1,|\alpha|_v^D).
\]
By (7) only finitely many ratios \(q\) occur, independently of \(\lambda,\mu\).
For fixed \(\lambda,\mu,j,q\) the equation
\[
                    \lambda(\alpha^j-q)\alpha^n=\mu(q-1)
\]
has at most one solution, since \(\alpha^j\ne1\).
Thus the number of good solution pairs with gap at most \(D\) is bounded by a constant depending only on the fixed data and \(D\).
Discarding at most that many indices leaves good solutions with gaps greater than \(D\).
In an interval of length \(N\) the total number of solutions is at most \((|\mathcal V|+1)(1+N/D)+O_D(1)\).
First let \(N\) tend to infinity and then \(D\) tend to infinity, proving (6).

### Consequences for a finite list

The proof of (2) also applies when \(A,B\) are torsion-free abelian subgroups of finite index in virtually abelian groups \(\widetilde A,\widetilde B\) satisfying (1) with tildes.
Use \(x\in A\setminus\widetilde B\) and continue to test membership in \(BA\), with the smaller factors.
Indeed the mixed commutator calculation still takes place in the two smaller factors.
In the field argument take \(D\) to be any conjugate of either larger group, so all centralizer and intersection arguments use (1) only for the larger groups.
In (4) the finite intersections of the smaller groups with the relevant conjugates are trivial by torsion-freeness.

Suppose now that the full inclusion in [C2052 (2)](Yin_C_A2052_v1.md#statement) holds for a finite list satisfying (1) there, allowing arbitrary virtually abelian groups.
One of the following must occur.

* Some \(B_j\cap B_iB_k\) is infinite for three distinct indices, relabeling indices as needed.
* For two of the groups \(C,D\) and chosen finite-index free abelian normal subgroups \(C_0,D_0\), the following holds for every positive integer \(l\).
  There are \(l\) distinct \(d_m\in D_0\setminus C\) and infinitely many distinct \(p_n\in C_0\) with \(d_m p_n\in C_0D_0\) for every \(m,n\).
  The column set may depend on \(l\).
  In particular the set of \(p_n\) satisfies (2) with \(B=C_0\) on every finite-index lattice of \(C_0\).
  The group \(\langle C_0,D_0\rangle\) contains an infinite abelian subgroup meeting both of the larger groups \(C,D\) only in finite groups.

To prove this fix the free abelian normal subgroups of finite index in advance, by taking cores.
Enumerate distinct \(x_m\in E,\ y_n\in F\) and color \(m<n\) by a competing pair for \(x_m y_n\), recording also the two factor cosets modulo the chosen lattices in one such factorization.
Use [the elementary infinite Ramsey argument in C2052](Yin_C_A2052_v1.md#two-elementary-facts-about-arrays), the pair case of [Ramsey's Theorem A](../literature/pdf/Ram30--umd.pdf#page=1), to pass to constant color.
Write \(x_m y_n=c_{mn}d_{mn}\) with \(c_{mn}\in C,\,d_{mn}\in D\).
If \(C=B_i\), then every \(y_n\) after the first lies in \(B_j\cap B_iD\), giving the first alternative.
If \(D=B_j\), every \(x_m\) lies in \(B_i\cap C B_j\), with the same consequence.

Otherwise use one fixed first row \(x_0\).
For \(n>m>0\) put \(v_m=x_m x_0^{-1}\in B_i\).
Then
\[
                   v_m c_{0n}=c_{mn}(d_{mn}d_{0n}^{-1}),
                   \qquad d_{mn}d_{0n}^{-1}\in D_0.
\]
To obtain one common base column for arbitrarily many rows, take a finite prefix of rows first and any later column \(k\).
The resulting formula
\[
 (d_{mk}d_{0k}^{-1})(c_{0k}^{-1}c_{0n})
                  =(c_{mk}^{-1}c_{mn})(d_{mn}d_{0n}^{-1})
                        \in C_0 D_0\qquad(n>k)
\]
has common columns but depends on \(k\).
The elements \(c_{0n}\) have bounded multiplicities, since coincident first factors give \(y_n^{-1}y_{n'}\in B_j\cap D\).
In a fixed column \(k\) the \(d_{mk}\) also have bounded multiplicities, since equal second factors give \(x_m x_{m'}^{-1}\in B_i\cap C\).
Both bounds are independent of \(k\).
Consequently one may take \(k\) sufficiently large, keep \(l\) distinct first factors \(d_{mk}d_{0k}^{-1}\) outside \(C\) since \(D_0\cap C=\{e\}\), and retain infinitely many distinct second factors \(c_{0k}^{-1}c_{0n}\).
The density conclusion follows from the preceding extension of (2).

Finally, fix one such row \(d\) and omit the identity column.
The commutators \([d^{-1},p_n]\) commute by the mixed calculation and are distinct, since a coincidence would force \(p_n p_{n'}^{-1}\) to centralize \(d\) and thus belong to \(C_0\cap D\).
None lies in \(C\), since that would give \(d^{-1}p_n d\in C\), and none lies in \(D\), since that would give \(p_n d p_n^{-1}\in D\).
Both are impossible by the infinite orders and almost malnormality.
If the abelian subgroup generated by these commutators met \(C\) or \(D\) infinitely, centralization of this intersection would put the whole subgroup inside that factor, a contradiction.
This proves the second alternative without asserting that arbitrarily many rows have an infinite common set of columns independent of \(l\).

### Repeated differences in a rectangle

Keep (1) and suppose that \(EF\subset BA\) for infinite \(E\subset A,\,F\subset B\).
If for some \(h\in B\) of infinite order the set \(Y=\{y\in F:yh\in F\}\) is infinite, then the subgroup
\[
           U=\langle [x^{-1},h]:x\in E\rangle
\]
is infinite abelian and the subgroups \(yUy^{-1}\), \(y\in Y\), lie in one abelian subgroup.
Indeed \(N=\langle C_x(y):x\in E,\, y\in F\rangle\) is abelian by the mixed commutator calculation, using the whole rectangle.
For \(y\in Y\),
\[
                  yC_x(h)y^{-1}=C_x(y)^{-1}C_x(yh)\in N .
\]
Equality \(C_x(h)=C_{x'}(h)\) forces \(x'x^{-1}\) to commute with \(h\), hence to lie in the finite \(A\cap B\) by (1).
Thus \(U\) is infinite.

In fact every virtually abelian subgroup \(D\) containing \(N\) must satisfy
\[
        |\{Dy:y\in Y\}|=\infty,\qquad
        U\ \subseteq\ \bigcap_{y\in Y} y^{-1}D y .
\]
The inclusion follows from the construction.
If there were only finitely many right cosets then infinitely many \(y\) would give the same coset as one \(y_0\in Y\).
Thus \(yy_0^{-1}\in D\) for those \(y\), and \(D\cap B\) would be infinite.
A normal abelian subgroup of finite index in \(D\), obtained by intersecting the finitely many conjugates of a finite-index abelian subgroup, meets \(B\) in an infinite subgroup.
All its elements centralize that intersection and thus belong to \(B\) by (1).
Normality now forces \(D\subset B\), again by (1).
It follows that \(U\subset B\) by conjugating back by \(y_0\).
For \(x\in E\setminus B\) we get \(x^{-1}h x\in B\), contradicting (1).

In particular \(D\) cannot be almost malnormal, a condition requiring \(D\cap gDg^{-1}\) to be finite for every \(g\notin D\).
Indeed two distinct cosets above already give two conjugations for which the intersection contains \(U\).
The resulting conjugate subgroups need not be distinct in this argument.
If every infinite abelian subgroup of \(Q\) lies in an almost malnormal virtually abelian subgroup, then each infinite-order difference occurs only finitely often on each side of any such rectangle, applying the argument also to \(F^{-1}E^{-1}\subset AB\) with the groups interchanged.

### Application to the support of a kernel projection

In [C2052](Yin_C_A2052_v1.md#decision-reviewed-projection-support) retain all hypotheses except the exclusion of (2) there.
Suppose at most two of the quotient subgroups are infinite.
When two are infinite, assume both are abelian and suppose either of the following holds.

* At least one of the two infinite quotient subgroups has rank one.
* Every infinite abelian subgroup of \(Q\) lies in an almost malnormal virtually abelian subgroup of \(Q\).

Then all conclusions of C2052 hold.
There is no additional condition on finite subgroups in the list beyond the retained hypotheses.

Only the step establishing strip support for [the array in C2052 (9)–(10)](Yin_C_A2052_v1.md#an-ordered-product-in-the-idempotent-identity) needs a new proof.
A strip means a finite union of rows and columns.
An array involving a finite subgroup already has this support.
Call the two infinite quotient subgroups \(A,B\) and take \(A\) first, with \(B\) of rank one in the first case.
For the opposite order one may use the adjoint, since the two subgroup matrices are selfadjoint even formally by injectivity of evaluation on their respective rings of fractions.
More explicitly, a formal product of the two matrices reduced to a sum with one polynomial factor per term has the same property after taking adjoints, and matrix multiplication reverses order there.

In the notation of C2052 on any of its selected fibers let \(T'(x,y)\), \(x\in A,\, y\in B\), be the finite rank array of a fixed entry after averaging over \(A\cap B\).
By the idempotent identity and (10) there its nonzero positions have \(xy\in BA\) or \(xy\) in a finite union of single left and right cosets of the groups and singletons.
Indeed each other mixed product involves a finite group.
For all but finitely many \(x\) only finitely many \(y\) meet these latter exceptions.
For a right coset \(D v\), the intersection \(x B\cap Dv\), when nonempty, is a right coset of \(xBx^{-1}\cap D\).
Thus an infinite intersection requires \(D=B\) and \(x\in B\), giving at most \(|A\cap B|\) choices of \(x\).
For a left coset \(vD\), the intersection is a left coset of \(B\cap D\) when nonempty.
An infinite intersection requires \(D=B\) and \(x\in vB\), again giving finitely many choices.
The same statement holds on interchanging rows and columns by inversion.
Remove these finitely many exceptional rows and columns as well as the rows with \(x\in B\) and columns with \(y\in A\).
Outside these deletions, each row and each column has only finitely many positions in the exceptional cosets.

#### The row functions

For each remaining \(x\) the function \(y\mapsto T'(x,y)\) on each right coset of the free abelian lattice \(Y\) of \(B\) in C2052 has the same zero set as the coefficient function of a bounded rational function on the torus of \(Y\), before deleting any columns.
Indeed the second factors after averaging are entries multiplied on the left by the indicated inverse basis elements of the finite intersection.
They remain in the subgroup ring of fractions there with bounded evaluation.
The decomposition by right cosets of \(Y\) has bounded coefficients as functions on the torus, by translating each coset back and compressing onto the lattice.
In the coordinates using the lifted monomial followed by the chosen representative the Fourier coefficients agree with those in the group basis up to the multiplication phase.
For the twisted basis this last point needs care.
For \(y=w v\) with \(w\in Y\) and \(v\) the representative, use the lifted monomial of \(w\) multiplied by \(u_v\).
The scalar change of basis at \(y\) is the same in every second factor, hence also for the full row.
It preserves the zero set, which is all that will be used.

#### One group of rank one

A bounded rational function on the circle has no pole on it after cancellation, since a pole would give essential unboundedness on a neighboring arc.
By partial fractions its Fourier coefficients on each of the two tails, parametrized outwards by \(n\ge0\), are eventually exponential polynomials \(\sum_i p_i(n)\beta_i^n\) with nonzero complex bases.
Indeed each pole strictly outside gives the positive coefficients by the binomial series and a pole strictly inside gives the negative ones by expanding in the inverse variable.
Terms at zero and the polynomial part contribute only finitely many coefficients.

For the stronger periodic zero set theorem see [the Skolem–Mahler–Lech attribution in R2010](../audits/reviews/Yin_R_A2010_v1.md#source-scope).
Here a direct density argument suffices.
Pass to a common positive step killing all roots of unity among ratios of bases, collect equal bases in each residue and discard zero polynomial coefficients.
On a residue with terms left the zero set has upper Banach density zero, meaning the proportions of zeros on intervals of length \(N\) tend uniformly to zero.
Induct on \(\sum_i(1+\deg p_i)\).
A single nonzero constant times an exponential never vanishes.
If the zero set had positive upper Banach density, then for some fixed \(j\ge1\) the set of starts of pairs of zeros at gap \(j\) would also have positive upper Banach density.
Indeed in intervals of density at least \(\delta>0\), at most \(1+N/D\) successive gaps can exceed \(D>2/\delta\), so one of the finitely many shorter gaps occurs a positive proportion of the time along a subsequence.
For the sequence \(h(n)\) take \(h(n+j)-\beta_1^j h(n)\).
It lowers the degree of the first polynomial by one, removing it if constant, and preserves every other degree by the choice of step.
Unless already in the base case the new expression has terms and contradicts induction.

Thus infinitely many nonzero entries of a remaining row would force a residue along either tail with proportion tending to one.
It is a progression in a finite-index free subgroup of \(B\).
Except for finitely many columns these entries require \(y\in F_x\), contradicting (2).
Every remaining row therefore has finite support.
Their span is finite dimensional, so a finite basis of such rows has a finite union of supports containing all of them.
Restoring the excluded rows gives strip support.

#### Arbitrary ranks under the additional group hypothesis

Suppose now that \(T'\) has no strip support.
Remove all rows having finite support.
Their span has a finite basis of such rows by finite rank, so this costs only finitely many columns in the support and leaves infinitely many infinite rows.
Write \(T'(x,y)=b_y(a_x)\) on a finite-dimensional complex vector space, with \(a_x\) vectors and \(b_y\) linear forms.
Choose a subspace \(V_0\) of smallest dimension containing \(a_x\) for infinitely many remaining row indices \(x\).
Use those rows only.
For any \(y\) with \(b_y|_{V_0}\ne0\), only finitely many of the rows can vanish at \(y\), since their vectors lie in a proper subspace of \(V_0\).

Fix one of these rows and a coset of \(Y\) where it has infinite support.
There is some fixed \(h\in Y\setminus\{e\}\) and there are infinitely many \(y\) for which the row is nonzero at both \(y,yh\).
In fact, for the corresponding torus function write \(p f=q\) with \(p,q\) Laurent polynomials and \(p\ne0\).
Fix a monomial of \(p\) at \(s\in Y\) with nonzero coefficient.
At every support point \(w\) of the Fourier coefficients of \(f\) except finitely many, \(sw\) lies outside the support of \(q\).
Thus the nonzero term at \(w\) in this convolution must be cancelled by a term at \(t^{-1}sw\), \(t\ne s\) in the support of \(p\).
One \(h=t^{-1}s\) recurs infinitely often.
The finitely many excluded columns cannot change this conclusion.

For these pairs consider the vectors \((b_y|_{V_0},b_{yh}|_{V_0})\) in \(V_0^*\times V_0^*\).
Choose a subspace \(W\) of smallest dimension containing infinitely many indexed pairs and keep those indices.
Both coordinates of each pair are nonzero.
For all but finitely many of the selected rows, evaluation on \(a_x\) in either coordinate gives a nonzero functional on \(W\), as is seen by fixing one pair and applying the minimality of \(V_0\).
For each such row only finitely many selected pairs can vanish in either coordinate, by minimality of \(W\).
Conversely at each pair only finitely many rows have a zero by the choice of \(V_0\).

We can therefore find infinite sets of rows \(E\) and pair indices \(Y'\) such that \(xy,x(yh)\in BA\) for all \(x\in E,\ y\in Y'\).
Indeed a failure requires a zero or an exceptional coset position and there are only finitely many failures per row or pair.
Choose unused rows and pairs alternately, each compatible with all the finitely many earlier choices.
This gives a rectangle \(E(Y'\cup Y'h)\subset BA\) with an infinitely repeated difference of infinite order, contradicting the preceding group argument.
Hence the array has strip support also in this case.

In both cases the formal reduction, linear injectivity and descent follow as in [C2052 after (10)](Yin_C_A2052_v1.md#the-remaining-linear-relation).
This argument leaves open the product condition for sparse infinite sets, the density test on arbitrary nonabelian finite extensions and the required Fourier cover for an arbitrary matrix in A0001.
In higher ranks the Laurent equation forces repeated differences but need not give density on a full lattice.
For example the bounded rational function \(1/(2-z_1)\) on a two-dimensional torus has all coefficients on one ray.
To apply the one-row bound to this case one would need further control on the output factors \(b_y\) in (4), since partitioning them modulo a cyclic direction in a rank-two group can give infinitely many classes.

### Source scope

The local search on 27 December 2026 UTC covered almost malnormal subgroups, products of two abelian subgroups, the local commutator calculation in Itô's theorem, valuation extensions and zeros of recurrence sequences.
The links above identify the inspected arguments and their uses.
The commutator and density arguments are included here and the valuation extension uses the cited Stacks Project interface including inseparable finite extensions.
These local sources sufficed for the deductions above.
No general literature classification of the sparse case is claimed.

## Current assessment

[Selected decision](#decision-reviewed-reversed-product)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:59 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Density bound for a single row of the reversed product, consequences for a list or repeated differences, and the two cases of the kernel projection theorem without the product condition. |
| argument | [Argument](#argument) | Local commutators and the affine action, specialization and the uniform density estimate for exponentials, the finite coloring, conjugate intersections and the Fourier argument on both sides. |
| dependency | [C2052](Yin_C_A2052_v1.md#decision-reviewed-projection-support) | The group hypotheses, twisted fiber decomposition and finite-rank arrays, strip reduction, character descent and implications for the original projection. The pair coloring is used in the statement on finite lists. |
| dependency | [C1298](Yin_C_A1298_v1.md#decision-reviewed-two-abelian-factors) | The local commutator calculation for two abelian groups in the indicated partial products. |
| dependency | [The26b U001](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | Extension of the nonarchimedean valuations to a finite field extension. |
| support | [Sha24](../audits/literature/Sha24/readme.md#yin) | Attribution for the local calculation in the argument of Itô's theorem, verified directly. |
| support | [R2010](../audits/reviews/Yin_R_A2010_v1.md#source-scope) | Attribution for the stronger zero set theorem, unused in the direct density argument. |
| support | [Ramsey, Theorem A](../literature/pdf/Ram30--umd.pdf#page=1) | The finite coloring of pairs, proved in C2052. |

### Decision reviewed-reversed-product

| Field | Value |
| --- | --- |
| date | 2026-12-27T09:05 |
| status | proved |
| reason | I accept the density estimate, the consequences for rectangles and the two cases of integral kernel trace. The finite list calculation uses one common infinite column set for each prescribed finite number of rows. The coverage requirement of C2052 remains. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Density bound for a single row of the reversed product, consequences for a list or repeated differences, and the two cases of the kernel projection theorem without the product condition. |
| argument | [Argument](#argument) | Local commutators and the affine action, specialization and the uniform density estimate for exponentials, the finite coloring, conjugate intersections and the Fourier argument on both sides. |
| dependency | [C2052](Yin_C_A2052_v1.md#decision-reviewed-projection-support) | The group hypotheses, twisted fiber decomposition and finite-rank arrays, strip reduction, character descent and implications for the original projection. The pair coloring is used in the statement on finite lists. |
| dependency | [C1298](Yin_C_A1298_v1.md#decision-reviewed-two-abelian-factors) | The local commutator calculation for two abelian groups in the indicated partial products. |
| dependency | [The26b U001](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | Extension of the nonarchimedean valuations to a finite field extension. |
| support | [Sha24](../audits/literature/Sha24/readme.md#yin) | Attribution for the local calculation in the argument of Itô's theorem, verified directly. |
| support | [R2010](../audits/reviews/Yin_R_A2010_v1.md#source-scope) | Attribution for the stronger zero set theorem, unused in the direct density argument. |
| support | [Ramsey, Theorem A](../literature/pdf/Ram30--umd.pdf#page=1) | The finite coloring of pairs, proved in C2052. |
| review | [R2022](../audits/reviews/Yin_R_A2022_v1.md#finding) | Independent review of the local conjugations, field and valuation arguments, all restrictions on products and both applications to the projection. |
