---
author: Yin
---

# Approximating all intertwiner dimensions by two modules with small acting algebras

A large space of intertwiners forces a large quotient of the source and a large submodule of the target on which the entire algebra acts through a common quotient of bounded dimension.
One can also make the two choices separately, before knowing the other representation, with the same bound on each acting algebra.
On a sufficiently long list one can then keep many indices with the **same** quotient algebra acting throughout.
The original maps from any selected quotient to any selected submodule keep their ranks.

I obtained the estimates for Yin on 26 December 2026 UTC for the [ordinary tensor comparison of C541](Yin_C_A0541_v1.md#scope-of-the-comparison) on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract).
The estimates apply in particular to [the order pairs of C1940](Yin_C_A1940_v1.md#three-common-coordinates) with arbitrary numbers of radical layers.
No finite presentation of the algebra or list of generators is needed.

## Statement

### Separate choices

Let \(A\) be any complex unital associative algebra.
For a finite-dimensional left module \(V\) let
\[
             b(V)=\dim_\mathbb C A/\operatorname{Ann}_A V,\qquad
             b(0)=0 .
\]
The annihilator is a two-sided ideal.
Take an integer \(m\ge1\).
Let \(V_-\) be the largest submodule maximizing
\[
             \dim S-\frac{\dim V}{m} b(S) \qquad(S\subseteq V).
                                                                    \tag{1}
\]
Take \(V_+\) to be the quotient dual to \((V^*)_-\), using the ordinary linear dual as a module over the opposite algebra.
Then
\[
             b(V_-),\,b(V_+)\le m .
\]
Each element acting nontrivially on one of these modules has rank there at least \(\dim V/m\).
The choices respect isomorphisms and repetition of the same module.

For nonzero \(X,Y\) of dimensions \(d,e\), respectively, write \(H(X,Y)=\operatorname{Hom}_A(X,Y)\).
Then
\[
       \boxed{\quad
       0\le \dim H(X,Y)-\dim H(X_+,Y_-)\le 2de/m .
       \quad}                                                       \tag{2}
\]
Here and below use the original \(d,e\) in the error even when the new sizes differ.
The inclusion of the smaller Hom space by composition with the quotient and inclusion preserves the rank of every map.
The same pair of choices works for a whole collection of modules, separately for every source and every target.
In particular, zero diagonal entries stay zero.

For a **single pair** one can use a further quotient \(\widetilde X\) of \(X_+\) and a submodule \(\widetilde Y\) of \(Y_-\) with the same error bound (2) and
\[
    \operatorname{Ann}_A\widetilde X=\operatorname{Ann}_A\widetilde Y.
                                                                    \tag{3}
\]
On each of these modules every nonzero action has rank at least \(d/m\) and \(e/m\), respectively.
If \(\dim H(X,Y)\ge\delta de\) with \(\delta>2/m\), their dimensions are at least \((\delta-2/m)d\) and \((\delta-2/m)e\), respectively.

The order \(1/m\) in (2) is necessary even if choices can depend on both modules.
Take \(A=\mathbb C^{2m}\) with pointwise product and take both modules to be \(L\) copies of the regular module.
Here \(d=e=2mL\), the Hom dimension is \(2m L^2\), and any quotient and submodule with acting algebras of dimension at most \(m\) retain at most \(m L^2\).
Indeed the coordinate idempotents split each module, and at most \(m\) coordinates can survive on either side.
The normalized loss is at least \(1/(4m)\).

### A common action on a long list

Let \(X_j,Y_i\) be nonzero finite-dimensional modules, \(1\le i,j\le n\), with no equality of sizes required.
Let \(l\ge2\) be an integer and suppose
\[
                           n\ge l^{2m+1}.
\]
There are \(l\) indices, a two-sided ideal \(I\) with
\[
                         \dim A/I\le m(2m+1),                       \tag{4}
\]
and, on these indices, quotients \(X'_j\) of \(X_j\) and submodules \(Y'_i\subseteq Y_i\), all killed by \(I\), such that
\[
          H(X'_j,Y'_i)=H((X_j)_+,(Y_i)_-)\quad(i\ne j)              \tag{5}
\]
inside \(H(X_j,Y_i)\).
Diagonal Hom dimensions can only decrease.
One may take \(I\) to be an intersection of annihilators of the two choices (1) at at most \(2m\) other indices, using the quotient choice on each source and the submodule choice on each target.

For the length problem of C1940 take \(A=\mathbb C[C_2*C_3]\) and a common original size \(D\).
With zero diagonal and off-diagonal Hom dimensions at least \(\delta D^2\), use \(m=\lceil4/\delta\rceil\).
The retained off-diagonal dimensions are at least \(\delta D^2/2\), and every lower bound on individual ranks survives, still in units of \(D\).
Thus the exact shared relations of the quotient in (4) can be imposed even when the original algebra images were arbitrarily large.
This gives no bound on length by itself.
The [three arrows of C1966](Yin_C_A1966_v1.md#statement) already allow a fixed finite-dimensional acting algebra.
In (3) and (9) there, the two diagonal actions are fixed and every word has upper right block in the sum of three fixed coefficient directions with arbitrary fixed-size matrix factors on the simple spaces.
Consequently the algebra image even on a direct sum over all the listed modules is bounded in dimension independently of their multiplicities and the list length.

## Argument

### Maximizing on a module

For two submodules \(S,T\) the annihilator of \(S+T\) is the intersection of the annihilators, and the annihilator of \(S\cap T\) contains their sum.
Taking codimensions gives
\[
                    b(S+T)+b(S\cap T)\le b(S)+b(T).
\]
Thus (1) is supermodular and takes only finitely many values.
A sum of maximizers is a maximizer, so the largest one exists.
Its value is nonnegative by comparison with zero.
This proves the bound on \(b\).
For \(a\in A\) nonzero on \(V_-\), the kernel of \(a\) there need not be a submodule.
Instead take the submodule killed by the ideal \(A a A\).
Put \(M=V_-\), \(T=\{v\in M:a A v=0\}\).
In the algebra acting faithfully on \(M\), let \(r\) be the dimension of the right ideal generated by the image of \(a\).
It has a basis consisting of \(r\) products \(a b_j\).
Each has rank at most that of \(a\), and their common kernel is \(T\).
The right ideal acts by zero on \(T\), so
\[
        r\,\operatorname{rank}(a|_M)\ \ge\ \dim M-\dim T
              \ \ge\ \frac{\dim V}{m}(b(M)-b(T))
              \ \ge\ \frac{\dim V}{m}r .
\]
This proves the assertion since \(r>0\).
Duality gives the quotient version.

Isomorphisms preserve the objective and largest choice.
On \(V^{\oplus h}\) invariance of the largest choice under independent scalar changes and permutations of copies makes it \(S^{\oplus h}\) for some submodule \(S\) of \(V\).
Indeed subtracting the identity from a change doubling a single coordinate gives its coordinate projection.
On such repeated submodules the objective is \(h\) times the original objective, since the annihilator is unchanged.
This proves the assertion on repetitions.

### Selecting both modules

Vary a right submodule \(P\subseteq X^*\) and a left submodule \(S\subseteq Y\).
Maximize
\[
 \Phi(P,S)=\dim\big(H(X,Y)\cap(S\otimes P)\big)
                            -\frac e m\dim P-\frac d m\dim S .        \tag{6}
\]
Again take the largest maximizing pair.
In fact the Hom spaces for the componentwise intersections are the intersections of the Hom spaces, by the conditions on images and on dual images.
The space for the componentwise sum contains the sum of those spaces.
This proves supermodularity and hence existence as for (1).

Put \(U=P^*\), the quotient of \(X\) by the annihilator of \(P\) in \(X\), and \(V=S\).
The selected space is exactly \(F=H(U,V)\).
Comparing (6) with the full pair gives
\[
               \dim F\ge\dim H(X,Y)-2de/m .                         \tag{7}
\]
For every ordinary linear subspace \(L\subseteq U\) and \(K\subseteq V^*\) we have
\[
 \begin{split}
 \dim\{f|_L:f\in F\} &\ge(e/m)\dim L,\\
 \dim\{f^*|_K:f\in F\} &\ge(d/m)\dim K .                            \tag{8}
 \end{split}
\]
Here \(f^*\) is the linear dual.
Indeed all maps in \(F\) vanishing on \(L\) vanish on \(A L\).
Replacing \(U\) in the pair by \(U/A L\) decreases the penalty by \((e/m)\dim A L\), and so decreases the Hom dimension by at least that much.
The dual calculation replaces \(V\) by the common kernel of the rows in \(K A\), proving the second bound.

For \(x\ne0\) in \(U\) we get \(\dim F x\ge e/m\).
For \(y\ne0\) in \(V^*\) we get \(\dim y F\ge d/m\).
If \(a x\ne0\), then \(aF x=F(a x)\) has dimension at least \(e/m\).
Similarly \(y a\ne0\) implies \((y F)a=(y a)F\) has dimension at least \(d/m\).
This gives (3) and both rank bounds on \(U,V\), since a nonzero action on either side first gives a nonzero action on the other.
The zero cases are simultaneous by (8).

### Recovering the algebra dimension

Assume first \(d,e>m^2\) and \(F\ne0\).
Write \(B\) for the common faithful algebra on \(U,V\), a quotient of \(A\).
For each \(x\in U\), all values on \(B x\) of an intertwiner are determined by the single value at \(x\).
Thus (8) gives
\[
                  (e/m)\dim B x\le\dim F x\le e .
\]
Choose \(x\) with \(\dim Bx\) maximal.
Then the map \(B\to U,\ b\mapsto b x\) is **injective**.
Indeed if \(a x=0\) then \(a U\subseteq B x\).
Otherwise for some \(w\) the vector \(a w\) is independent of a basis \(b_i x\) of \(B x\).
For all sufficiently small nonzero \(t\), the \(b_i(x+t w)\) and \(t^{-1}a(x+t w)=a w\) are independent, contrary to maximality.
But a nonzero element of \(B\) has rank on \(U\) at least \(d/m>m\).
This proves injectivity and \(\dim B\le m\).

More precisely, take any submodule \(T\subseteq V\), and let \(J\subseteq B\) be its annihilator in \(B\).
Then \(\dim Jx=\dim J=b(V)-b(T)\).
The values of \(f\) on \(Jx\) are determined by \(f(x)\) modulo \(T\), since \(f(a x)=a f(x)\) for \(a\in J\).
By (8),
\[
                (e/m)(b(V)-b(T))\le\dim V-\dim T .                  \tag{9}
\]
Thus \(V\) has value in (1) at least that of each of its submodules, with ambient dimension \(e\).
Use \(T=V\cap Y_-\).
Supermodularity implies \(V+Y_-\) is also a maximizer, so \(V\subseteq Y_-\).
The dual proof, using a row \(y\) on \(V\) separating \(B\) by the same maximality argument, gives \(P\subseteq(X^*)_-\).
Both containments also hold for the zero pair.

To remove the size assumption, replace \(X,Y\) by \(h,k\) copies respectively, large enough for both estimates.
As for (1), the largest pair in (6) on these repetitions is a pair of repetitions by invariance under the independent copy changes.
On such pairs (6) is multiplied by \(hk\), including the penalties, so the largest pair is precisely the repeat of the original one.
The containments just proved descend by the repetition property of (1).
This proves the claimed selections with \(\widetilde X=U,\ \widetilde Y=V\).
The size lower bounds follow from (7) and the upper bounds \(\dim F\le e\dim U,d\dim V\).
The Hom inclusion for (2) follows by using the intermediate quotient \(X_+\) and intermediate submodule \(Y_-\).
A surjection before and injection after a map preserve its rank.

### Simultaneous restriction of the algebra

For each index take the finite-dimensional subspace \(L_i\subseteq A^*\) spanned by the matrix coefficients of the actions on \((X_i)_+\) and \((Y_i)_-\).
Its annihilator is the intersection of their annihilator ideals.
Thus \(\dim L_i\le 2m\), since each list of coefficients spans the dual of its own algebra image, pulled back to \(A^*\).

The following selection works with any finite collection of subspaces of dimension at most \(h\).
From at least \(l^{h+1}\) spaces one can keep \(l\) indices and take a sum \(W\) of at most \(h\) of the other spaces of dimension at most \(h(h+1)/2\) in total, so that the retained spaces have pairwise disjoint images modulo \(W\).
Begin with \(W=0\).
For current images of dimension at most \(r\) with at least \(l^{r+1}\) remaining indices, join two indices by an edge if their images have nonzero intersection.
If all degrees are smaller than \(l^r\), repeatedly keeping a vertex and removing it with its neighbors gives at least \(l\) independent vertices.
Otherwise add one space of degree at least \(l^r\) to \(W\) and retain only its neighbors.
This costs at most \(r\) dimensions and reduces the bound on their dimensions modulo the new \(W\) to \(r-1\).
At \(r=0\) there are no edges, proving the selection.

Apply this with \(h=2m\) and let \(I\) be the annihilator of \(W\) in \(A\), the whole algebra if there were no additions.
It is an intersection of the indicated ideals, with codimension \(\dim W\).
Take the quotient of \((X_j)_+\) by \(I(X_j)_+\) and the submodule of \((Y_i)_-\) killed by \(I\).
For \(i\ne j\) and a map \(f\) on the right of (5), every function
\[
                    a\longmapsto y f(a x)=y a f(x)
\]
for a vector \(x\) and a row \(y\) of these two separate choices lies in \(L_j\cap L_i\subseteq W\).
All vanish on \(I\), so \(f\) already factors through the new quotient and has image in the new submodule.
This proves (5) with no further loss off the diagonal.
The length assertion follows by taking the order pairs as modules with the given generators and applying (2).

## Current assessment

[Selected decision](#decision-reviewed-small-acting-algebras)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:51 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Separate canonical choices and their uniform error, common faithful action for a pair, lower example, list selection and length application. |
| argument | [Argument](#argument) | Full variational and evaluation arguments, repetition, estimate (9), finite selection and simultaneous factorization. |
| dependency | [C1940](Yin_C_A1940_v1.md#decision-reviewed-three-coordinates) | Order pair formulation of the finite matrix length question with the individual rank condition. |
| dependency | [C1966](Yin_C_A1966_v1.md#decision-reviewed-extension-arrows) | The construction by two fixed simple types and three arrows in (3) and (9) for the limitation of a bounded acting algebra. |

### Decision reviewed-small-acting-algebras

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:57 |
| status | proved |
| reason | I accept the proof and both dimension normalizations. Equality of annihilators in (3) concerns one pair. The longer list shares an annihilating ideal, with no equality requirement on the individual annihilators. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Separate canonical choices and their uniform error, common faithful action for a pair, lower example, list selection and length application. |
| argument | [Argument](#argument) | Full variational and evaluation arguments, repetition, estimate (9), finite selection and simultaneous factorization. |
| dependency | [C1940](Yin_C_A1940_v1.md#decision-reviewed-three-coordinates) | Order pair formulation of the finite matrix length question with the individual rank condition. |
| dependency | [C1966](Yin_C_A1966_v1.md#decision-reviewed-extension-arrows) | The construction by two fixed simple types and three arrows in (3) and (9) for the limitation of a bounded acting algebra. |
| review | [R1958](../audits/reviews/Yin_R_A1958_v1.md#finding) | Independent review of both optimizations and repetition, the action and dimension bounds, sharp order, simultaneous selection and the scope of the length comparison. |
