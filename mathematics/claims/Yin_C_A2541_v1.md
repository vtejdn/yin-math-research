---
author: Yin
---

# Finiteness of integral coefficient tuples under a capacity bound

On 30 December 2026 UTC for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) I tested how large the blocks remaining in C2540 (8) can be.
The issue persists when every signed sum of the coefficients is singular.
I control the changes of integral representatives by following the directions already reached in the cokernel.

## Statement

Consider the tuples \(A_1,\ldots,A_d\in M_n(\mathbb Z)\) from [C2540](Yin_C_A2540_v1.md#statement), allowing arbitrary positive \(n,d\).
Use the ordinary, unnormalized capacity
\[
 c=\inf_{V>0}\frac{\det(\sum_i A_i V A_i^{\mathsf T})}{\det V},
\]
where the trials are complex positive definite matrices.
Assume
\[
 \dim\sum_i A_i E\ge\dim E\quad(E\le\mathbb C^n),\qquad
 \dim\sum_i A_i E>\dim E\quad(0\ne E\subsetneq\mathbb Q^n).           \tag{1}
\]
The second condition uses rational spaces only.

For \(c\le H\), where \(H\ge1\) is any integer, there are only finitely many such tuples after removing zeros and allowing common left and right changes in \({\rm GL}_n(\mathbb Z)\).
The proof gives computable upper bounds depending on \(H\) alone for \(n\), the number of nonzero matrices and the sum of absolute values of entries after the two changes.
Consequently every injective integral group-ring matrix at this capacity has the same logarithm as one of computably bounded size and coefficient sum over the very same group.
For the entire torsion-free class the uniform question of A0006 is equivalent to asking for a bound in terms of capacity alone on injective inputs.
See [(10) and the two consequences](#consequences-for-the-original-questions) for the quantifiers.

## Argument

It will suffice to bound the number of vertices in certain trees of independent lattice vectors.
In particular we do not need an a priori bound on the matrix size of a nonsingular substitution of the letters.

Throughout the proof, a bounded quantity is bounded by an effectively computable function of \(H\) alone.
When there are auxiliary bounds we specify them, and all the estimates are uniform in the number of labels.
Norms of matrices are operator norms unless the Hilbert-Schmidt norm \(\|\cdot\|_2\) is indicated.
The latter uses full matrix trace.

### Choice of real metrics

There are real changes \(S,T\) with \(|\det S|=|\det T|=1\) such that, writing \(X_i=SA_i T\), we have
\[
  \left\|\sum_i X_i^*X_i\right\|,\
  \left\|\sum_i X_i X_i^*\right\|\le e^{2a/n},\qquad
                    a=1+\log H .                                    \tag{2}
\]
Indeed use the energy identity in C2540 (2), rescaling the two factors by opposite positive scalars to give each determinant modulus one.
For positive definite \(L=S^* S,\ R=TT^*\) the objective is \(\sum_i\operatorname{Tr} L A_i R A_i^*\).
It has the same infimum on real and complex metrics.
Here are details of the midpoint argument.
Connect \(L\) to its entrywise conjugate by \(L(t)=L^{1/2} (L^{-1/2}\bar L L^{-1/2})^t L^{1/2}\), and likewise for \(R(t)\).
Their determinants stay one.
The midpoint is real, since it is the unique positive solution of \(Z L^{-1} Z=\bar L\), by taking the positive square root after multiplication on both sides by \(L^{-1/2}\).
This equation is unchanged in solution set on interchanging \(L,\bar L\), by inversion.
Diagonalize the two matrices raised to powers in these paths.
The objective becomes a sum of exponentials of real linear functions of \(t\), with nonnegative weights given by squared moduli of entries of \(L^{1/2} A_i R^{1/2}\) in the two eigenbases.
The endpoint values agree by reality of the coefficients, so convexity proves the assertion.

On a real sequence approaching the infimum, the two sums in (2) have traces tending to \(n c^{1/n}\) and determinants at least \(c\).
For the determinant bound use (2) of C2540 on one side, and equality of the infima for a tuple and its transpose by interchanging and transposing the scalar changes.
Arithmetic and geometric means force both eigenvalue lists to tend to the constant \(c^{1/n}\) for fixed \(n\).
Indeed they are bounded and any subsequential limit has product at least \(c\) and this prescribed sum.
This proves (2).
It is not necessary to compute these metrics.

### Ranges of lattice slopes

The maps \(X_i\) take the Euclidean lattice \(\Lambda=T^{-1}\mathbb Z^n\) to \(\Xi=S\mathbb Z^n\), each of covolume one.
A rational subspace now means one spanned by lattice vectors in the relevant coordinates.
For such a space write its volume for the covolume in it of the intersection lattice.
Use the [rational flag of C692](Yin_C_A0692_v1.md#the-rational-flag-of-a-real-metric) on each lattice.
Use half the slopes there, so they are logarithms of covolumes per dimension on the successive orthogonal quotients, listed with multiplicity in nondecreasing order.
Write \(l_j\) for the slopes of \(\Lambda\) and \(k_j\) for those of \(\Xi\), \(1\le j\le n\).
Each list sums to zero.
Write \(\Lambda_t,\Xi_t\) for the flag subspaces up to and including slope \(t\).
On each successive quotient of slope \(s\), every rank \(r\) sublattice has volume at least \(e^{rs}\).
Consequently every further rational quotient of dimension \(r\) of this piece has quotient lattice of covolume at most \(e^{rs}\), by the product formula for the kernel and quotient volumes.

For an integral map of these lattices of norm at most \(e^{a/n}\), the image of \(\Lambda_t\) lies in \(\Xi_{t+a/n}\).
To see this, project the image to the quotient by \(\Xi_{t+a/n}\).
If the map there is nonzero, take the first source piece on which it becomes nonzero and the first target step containing its image.
It induces a nonzero map of the corresponding pieces by projection to the last target quotient in this step.
It has norm at most \(e^{a/n}\), since the preceding source step is killed and both metrics are quotient metrics.
If its rank is \(r\), the volume of the image lattice is at most \(e^{r(t+a/n)}\), using the preceding quotient estimate on the source modulo the kernel.
On the target piece of slope strictly above \(t+a/n\) it must be larger.
This proves the inclusion.

Apply the inclusion simultaneously to all \(X_i\).
At \(t=l_j\), \(j<n\), the space \(\Lambda_t\) has dimension at least \(j\), so by strictness its images span at least \(j+1\) dimensions if it is proper, and all \(n\) dimensions otherwise.
Thus \(k_{j+1}\le l_j+a/n\).
We also have \(k_1\le l_1+a/n,\ k_n\le l_n+a/n\).
Summing the first inequalities gives
\[
              l_n-k_1\le(n-1)a/n,
\]
so all slopes of both lattices belong to \([-a,a]\), including when \(n=1\).

In particular, on both lattices and their duals every rank \(r\) sublattice has covolume at least \(e^{-ar}\).
For the original lattices this follows by intersecting with the flag and projecting each increment to its quotient.
These projections cannot increase the quotient volumes, and the dimensions add to \(r\).
Similarly every rank \(r\) rational quotient of the whole lattice has covolume at most \(e^{ar}\).
Indeed filter it by the projected flag.
On each increment the natural map from the corresponding source piece is a contraction, so the images of lattice vectors span a sublattice of at most the indicated bound by the estimate on quotients of one piece.
Passing to the primitive lattice can only decrease volume.
Taking duals gives the lower bound on every dual sublattice, since the dual of an orthogonally projected lattice is the intersection of the dual with the projection space.
The empty volume is one.

We record two elementary lattice bounds we will use.
A Euclidean lattice of dimension \(s\ge1\) and covolume \(v\) has a nonzero vector of length at most \(2\sqrt s\,v^{1/s}\).
A cube of side \(2v^{1/s}\) has volume larger than a fundamental parallelepiped, so two distinct points in the cube coincide modulo the lattice by adding the volumes of the parts cut out by translates of that parallelepiped.
Also in bounded dimension with bounded covolume and a strictly positive lower bound on lengths, one can bound the lengths of some lattice basis.
Indeed choose a shortest vector and project off it.
The projected covolume is divided by its length, and the shortest projected length is at least \(\sqrt3/2\) times its length by lifting with component along it at most half that length.
Apply induction and lift the resulting basis in this manner.
The inverse norm of the basis matrix is then bounded whenever the volume has a strictly positive lower bound, by the product of the singular values.

### The signed sum

For the real \(X_i\) in (2) we have
\[
  \sum_i\|X_i\|_2^2\le n e^{2a/n}\le n+e^{2a}-1 .
\]
The last step follows by convexity along the interval from zero to one, evaluated at \(1/n\).
Use \(Z=\sum_i X_i u_i\) on free generators and write \(D_0=e^{2a}-1\).
The argument in [C2540 (4)–(5)](Yin_C_A2540_v1.md#comparison-with-independent-free-letters) gives
\[
 \begin{split}
   \mathrm t\big((|Z|-I)^2\big)&\le D_0,\\
   \left\|\sum_i X_i^* X_i-I\right\|_2^2+
           \sum_{i\ne j}\|X_i^*X_j\|_2^2,\quad
           \sum_{i\ne j}\|X_i X_j^*\|_2^2
       &\le B:=(2e^a+1)^2 D_0 .                                    \tag{3}
 \end{split}
\]
For the second line use the two bounds in (2) to give \(\|Z\|\le 2e^a\) by the first-letter decomposition.
This replaces the numeric norm bound in C2540.

For independent uniform signs \(\epsilon_i\), set \(M=\sum_i \epsilon_i X_i\).
By the sign calculation before C2540 (6), the probability of \(\|M\|_2^2\le\sum_i\|X_i\|_2^2\) is at least \(1/60\).
As in (6) there, the expectation of
\[
            \|M^*M-I\|_2^2+
            \sum_j\|M^* X_j-\epsilon_j X_j^* X_j\|_2^2
\]
is at most \(3B\), by the orthogonality of sign products indexed by unordered pairs.
We can therefore choose signs making this quantity at most \(360B\) and \(\|M\|_2^2\le n+D_0\) at once.
Absorb the signs into the \(X_i\) from now on, so \(M=\sum_i X_i\).
All the lattice and dimension conditions are unchanged.

Let \(N=\ker M,\ U=(\operatorname{im}M)^\perp,\ r=\dim N=\dim U\), with orthogonal projections \(P_N,\pi\) onto these spaces respectively.
Thus \(r\le360B\).
If \(n=r\) we already have a size bound.
For \(n>r\) let \(p\) be the product of all positive singular values of \(M\).
We have
\[
   e^{(D_0+r)/2}\ \ge\ p
   = d_0\,\operatorname{vol}(N\cap\Lambda)\operatorname{vol}(U\cap\Xi^*)
   \ \ge\ d_0 e^{-2ar},\quad
   d_0=[\Xi\cap\operatorname{im}M:M\Lambda].                         \tag{4}
\]
Here and below the superscript star on a lattice denotes its Euclidean dual.
The upper bound follows from \(2\log t\le t^2-1\).
To get equality, the lattice projected from \(\Lambda\) to \(N^\perp\) has covolume reciprocal to the first volume on the right, and \(M\) multiplies that projected volume by \(p\).
The volume of \(\Xi\cap\operatorname{im}M\) equals that of \(U\cap\Xi^*\), by taking the quotient lattice \(\pi\Xi\) and using \(\operatorname{vol}\Xi=1\).
This gives (4), including finiteness of the index since the rational images have full rank in their span.

Thus \(d_0\) and both volumes on the right are bounded, since neither volume can be below \(e^{-ar}\).
Both lattices have bases of bounded length by the lattice bounds above.
In particular \(\pi\Xi\) has a basis and inverse basis of bounded norm by duality.
Also the least positive singular value of \(M\) is at least \(e^{-2ar-(D_0+r+1)/2}\), by the same upper estimate as in (4) on all other positive singular values.
Write \(M^\dagger\) for the inverse between the orthogonal supports, zero on \(U\).
Its operator norm is bounded, and
\[
           \|M^\dagger-M^*\|_2\le\|M^\dagger\|\|M^*M-I\|_2
\]
by singular values.

### Products of two different indices

Take any real map \(L:U\to\mathbb R^n\) of bounded norm, with values in the target space of \(M\).
The bounds in this paragraph may also depend on a bound for \(\|L\|\).
Set
\[
          J=M^\dagger(I-L\pi),\qquad B_i=JX_i .
\]
Then \(\sum_i B_i=I-P_N\) and all their images belong to \(N^\perp\).
We have uniform bounds
\[
       \left\|\sum_i B_i^*B_i\right\|\le C,\qquad
                  \sum_{i\ne j}\|B_iB_j\|_2^2\le C .                 \tag{5}
\]
The first follows from (2) and the operator norm bound on \(J\).
For the second, \(\|J-M^*\|_2\) is bounded by the previous estimate and the additional term \(\|M^\dagger\|\|L\|\sqrt r\).
For any real matrix \(E\),
\[
                \sum_{i,j}\|X_i E X_j\|_2^2\le e^{4a}\|E\|_2^2
\]
by summing over \(i\) and then over \(j\) in (2).
It remains to bound \(\sum_{i\ne j}\|X_i M^* X_j\|_2^2\), since the extra left factor \(J\) has bounded norm.
Expand \(M^*X_j\) as \(X_j^*X_j\) plus the error in the sign test.
The sum for the first term is at most \(e^{2a}\sum_{i\ne j}\|X_i X_j^*\|_2^2\).
The sum for the error is at most \(e^{2a}\) times its summed squared norm by (2).
Apply (3) and the sign choice.
In particular (5) holds even with arbitrarily many labels and changing \(L\) of bounded norm.

### A volume bound from paths of independent vectors

Here is the estimate used twice below.
Start with a finite ordered independent list of vectors of \(\Lambda\) as roots.
For a family of maps \(C_\nu\) with
\[
                            \sum_\nu\|C_\nu\|_2^2\le K
\]
process the accepted vectors in their order of acceptance, beginning with all the roots.
For each vector \(v\) offer one child per map, accepting it at the end of the list if it is independent of the current list.
At the time of its offer the child must be in \(\Lambda\) and coincide with \(C_\nu v\) modulo the span of the current list.
In particular a rejected offer has \(C_\nu v\) in that span.
The process can stop at any point in this order.

For every accepted vector \(v\), let \(q_v>0\) be its length after orthogonal projection off all earlier vectors, and \(e_v\) the resulting unit vector after normalization.
For a child \(w\) of \(v\) using \(C_\nu\),
\[
                       q_w/q_v=|\langle e_w,C_\nu e_v\rangle| .
\]
Indeed every earlier parent has already been processed using this map, so its image is in the span preceding \(w\).
All these entries are distinct positions for their respective maps since each parent and its label have at most one accepted child together.
Thus the sum of squares of all edge ratios is at most \(K\).
Let \(R_0=\sum_{\rm roots}q_v^2\), and use distance in edges from the root as depth.
At depth \(j\) we get
\[
            \sum_{\mathrm{depth}\ j} q_v^2\le R_0 K^j/j!,
       \qquad
            e^{-a l}\le\prod_{v} q_v,\quad
                       l\le e^{2a+K} R_0 ,                          \tag{6}
\]
where \(l\) is the total number accepted.
For each root, paths use distinct sets of \(j\) edges.
The sum of products of squared ratios is at most \(K^j/j!\) by expanding the power and retaining distinct factors in all orders.
The volume bound is that on sublattices of \(\Lambda\), and the last bound follows by the arithmetic and geometric mean inequality applied to the \(l\) squared lengths.

We also need the following variant when the final list spans \(n\) dimensions.
Suppose \(K\) and \(R_0/n\) are bounded, and for each fixed depth \(j\) the number of vertices at depth at most \(j\) has a computable bound independent of \(n\).
Then \(n\) is bounded.
Choose a bounded \(J_0\) so large that \((R_0/n)\sum_{j>J_0} K^j/j!\le e^{-4a-4}\), using a common upper bound for both parameters.
If at most \(h\) vertices occur through depth \(J_0\) and \(n>2h\), the later vertices have average squared length \(q_v^2\) at most \(2 e^{-4a-4}\).
Each earlier squared length is at most \(Cn\), where \(C\ge1\) bounds \(e^K R_0/n\).
We obtain
\[
         e^{-2an}\le\prod_v q_v^2
              \le (Cn)^h (2e^{-4a-4})^{n/2}.
\]
This gives a computable upper bound, since it implies \(n\le h\log(Cn)\), and \(\log n\le\sqrt n\).

### The case of an invertible signed sum

For \(r=0\) take \(L=0\), so \(B_i=M^{-1}X_i\).
By (4), \(d_0 B_i\) preserve \(\Lambda\), since \(d_0\Xi\subseteq M\Lambda\).
Take a shortest nonzero \(v\in\Lambda\) and use as roots \(v\) and an independent extension from all \(d_0 B_i v\).
Their summed squared lengths are at most \(C\|v\|^2\le 4 C n\) by (5).
Use all the maps
\[
                          C_{ij}=d_0^2 B_i B_j,\qquad i\ne j .
\]
Their summed squared norms are bounded by (4) and (5).
Use the actual images with no corrections in (6).

The resulting span is invariant under every \(B_i\).
In fact all words in the \(B_i\) are linear combinations of products of mixed pairs followed by at most one single letter.
To see this use induction on length, retaining the first two factors when they differ and using
\[
                        B_i^2=B_i-\sum_{j\ne i} B_j B_i              \tag{7}
\]
otherwise.
This identity follows from \(\sum_j B_j=I-P_N\) and \(P_N B_i=0\), also for singular \(M\).
The span of the above list is therefore exactly the span of the word images of \(v\).
A nonzero rational invariant space \(E\) has every \(X_i E\) inside \(M E\), so (1) forces the span to be the whole space.

At each fixed depth \(j\) the sum of the **original** squared lengths of the accepted vectors is at most \(C\|v\|^2 K^j\), using \(\sum_{i\ne l}\|C_{il}\|_2^2\le K\) at each step.
Since each accepted vector has length at least \(\|v\|\), the number at bounded depth is bounded even when \(d\) varies.
The variant of (6) gives the desired bound on \(n\).

### Correcting lifts in the singular case

Suppose \(0<r<n\).
We explain the relation to the [second Wong sequence of Ivanyos, Karpinski, Qiao and Santha](../audits/literature/IKQS13/Yin_U001.md#ikqs13-u001).
For the pair given by \(M\) and the span of the \(X_i\), the successive inverse images in that iteration start with \(N\) and take a space \(E\) to \(M^{-1}(\sum_i X_i E)\).
In particular strictness forces growth of a proper nonzero rational space containing \(N\) in this iteration.
Indeed the intersection of its image span with \(\operatorname{im}M\) loses at most \(r\) dimensions and taking the preimage adds \(r\).
To use the small sum in (5), we will instead keep track of the part already reached in the cokernel and use **two** inverse steps at a time, correcting both steps by lattice vectors.
No rank algorithm is assumed.

Start with \(E=N\).
At the beginning of each pass \(E\supseteq N\) is spanned by a bounded number of lattice vectors of bounded length.
Use a list \(v_1,\ldots,v_s\) of this kind, including the fixed basis of \(N\cap\Lambda\) from (4).
All bounds during one pass may depend on the entering bounds for this list.
Put
\[
                        F=\sum_i \pi X_i E\ \subseteq U .
\]
Choose elements \(y_j\) from the \(X_i v_l\) such that the \(\pi y_j\) form a basis of \(F\).
Let \(L\) send \(\pi y_j\) to \(y_j\) and vanish on the orthogonal complement of \(F\) in \(U\).
Let \(d_1\) be the index of the lattice on these \(\pi y_j\) in \(F\cap\pi\Xi\).
If \(F=0\) take \(L=0,\ d_1=1\).

Both \(d_1\) and \(\|L\|\) are bounded.
Indeed the \(y_j\) have bounded lengths by (2), and the \(\pi y_j\) have integer coordinates of bounded size in the controlled basis of \(\pi\Xi\) after (4).
By a nonzero minor of their coordinate matrix, the index is bounded by the absolute value of this minor.
In detail projection to those coordinate rows is injective on the span and places its primitive lattice inside the full integer lattice on those rows.
The same minor and the bounded basis and inverse basis give a positive lower bound on the least singular value of the column list, by the inverse of that square minor.
This gives the norm bound.

Use this \(L\) in (5), and put \(D=d_0 d_1\).
For \(v\in\Lambda\) such that \(\pi X_i v\in F\), we have
\[
              D(I-L\pi) X_i v\in M\Lambda .                         \tag{8}
\]
Indeed \(d_1 L\pi X_i v\) is an integral combination of the \(y_j\), and \((I-L\pi)X_i v\) lies in the image of \(M\).
Now use the index \(d_0\) in (4).
Thus we may take
\[
               b_i(v)=D B_i v+\kappa,\qquad
                   b_i(v)\in\Lambda,\quad \kappa\in N,\quad
                   \|\kappa\|\le C_N,                               \tag{9}
\]
by starting with a lattice preimage in (8) and reducing its kernel component modulo the bounded basis of \(N\cap\Lambda\).
One can take \(C_N\) to be the sum of those basis lengths.
The choice need not be additive.

Initialize the root list by an independent spanning subset for \(E\), extended by a maximal independent selection from the vectors \(b_i(v_l)\).
Their span is exactly \(E+\sum_i B_i E\), because \(N\subseteq E\).
All roots have bounded length.
Their number is bounded too.
For each \(l\) the sum of squared lengths of the \(D B_i v_l\) is bounded by (5).
Their projections are in the lattice on \(N^\perp\) obtained by projecting \(\Lambda\) off \(N\), by (9).
Each nonzero such projection has length at least \(e^{-a(r+1)}/\operatorname{vol}(N\cap\Lambda)\), by appending a lift to the basis of the kernel lattice and using the lower volume estimate.
Thus only boundedly many nonzero ones occur, and a zero projection gives no new root.

Use (6) with the maps \(C_{ij}=D^2 B_i B_j,\ i\ne j\), whose squared norms sum to a bounded number.
Before processing a parent \(v\), test that \(\pi X_j v\in F\) for every \(j\).
Form \(b_j(v)\) and test \(\pi X_i b_j(v)\in F\) for all \(i,j\).
If either test fails, stop this pass at once.
Otherwise offer
\[
                           b_i(b_j(v)),\qquad i\ne j .
\]
These are lattice vectors and their differences from \(C_{ij}v\) lie in \(N+B_i N\), a subspace of the span of the **initial** roots.
This is the reason to include the first images of the entering list before using the mixed products.
The orthogonal lengths in (6) therefore satisfy exactly the same bound as before.

By (6) every accepted list has bounded length as a list, including any prefix before stopping.
The number of parents processed is thus bounded.
Each application of (9) increases the vector norm to at most \(D\|J\|e^a\) times the old norm plus \(C_N\), so every accepted or tested vector has bounded norm.
If a test fails on \(v\) or on \(b_j(v)\), adjoin that particular lattice vector to the entering list, enlarge \(E\) to the resulting span and start another pass.
The subspace \(F\) strictly increases, and the required bounds at the start of the next pass hold.
There can be at most \(r\) such increases.

When no test fails, let \(E'\) be the span of the accepted list.
The offer rule and the location of the errors in the initial span show that \(E'\) is generated from \(E+\sum B_i E\) by the mixed products.
Both inclusions follow, since every accepted vector is a mixed product of an earlier vector up to initial terms, and the images of every processed vector belong to the final span.
By (7) this is the full word span of \(E\), so each \(B_i\) preserves it.
The tests also give \(\pi X_i E'\subseteq F\) for every \(i\).
For \(v\in E'\),
\[
                  X_i v=M B_i v+ L\pi X_i v,
\]
because \((I-L\pi)X_i v\in\operatorname{im}M\).
It follows that
\[
        \dim\sum_i X_i E'\le\dim M E'+\dim F
                                  \le\dim E'-r+r=\dim E'.
\]
This is a nonzero rational space, so (1) forces \(E'\) to have dimension \(n\).
The bound in (6) is now the required bound on \(n\).

### Returning to integer bases

With \(n\) bounded in either case, both unimodular lattices have bases and inverse bases of bounded norm by the lower bound \(e^{-a}\) on nonzero lengths and the elementary lattice estimates.
Undo the signs absorbed in the \(X_i\) after (3) and represent the resulting \(S A_i T\) in these two bases.
The resulting integer matrices differ from the original \(A_i\) by common left and right changes in \({\rm GL}_n(\mathbb Z)\).
Their sum of squared Hilbert-Schmidt norms is bounded by (2) and the two basis bounds.
For integer entries this bounds both the sum of absolute values and the number of nonzero labels.
All bounds can be obtained from the stated upper and lower estimates by rounding upper bounds up and strictly positive lower bounds down to positive rationals.
One uses bounded iteration, including the factorial tail in (6) for which a ratio of at most one half suffices beyond \(2K\), and at most \(360B+1\) passes in the singular case.
They do not require a bound on a lattice index computed using a number of columns that grows with the original dimension.

### Consequences for the original questions

Return to integral group-ring matrices \(A=\sum_i A_i g_i\) acting by left convolution, with regular group trace summed on matrix diagonals and zero omitted in \(\mathcal P(A)\).
For any injective square input, the first inequality of (1) holds by C2540.
The following applies over **every** discrete group, for the injective square input just specified.
At capacity \(c\le H\), the actual value \(\mathcal P(A)\), allowing \(-\infty\), is the sum of at most
\[
             \frac{\log H}{\log(1+10^{-6})}                            \tag{10}
\]
values on injective inputs of computably bounded size and coefficient sum, using only the original group labels.
All the contributing coefficient tuples satisfy (1) and have capacity in \([1+10^{-6},H]\).
Indeed take a longest pair of rational flags in [C2540 (8)](Yin_C_A2540_v1.md#counting-the-possible-nontrivial-diagonal-blocks).
Use its product formula and reduction to injective diagonal blocks.
Apply the finiteness statement separately to every retained block.
The two unimodular changes preserve its logarithm by multiplicativity.
Taking a direct sum recovers the original logarithm in a single bounded size if desired, with the identity for an empty sum.
Labels may be kept separate even if their group values coincide.

For the whole torsion-free class, this gives the following equivalence for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).

* A finite lower bound in terms of size and total absolute coefficient sum, for all square inputs, is equivalent to a finite lower bound on **injective** square inputs in terms of an upper bound on the ordinary capacity alone.
  An explicit bound on either side gives an explicit bound on the other.
* Individual finiteness on all inputs is equivalent to testing injective tuples satisfying (1) and of capacity strictly above one, with no common upper bound on the capacity in this individual question.

For injective inputs the first implication follows from (10), and the reverse one from \(c\le\det\sum_i A_i A_i^*\le(\sum_i\|A_i\|_2^2/n)^n\), using collected coefficients.
The sum of squared norms is at most the square of the total absolute coefficient sum.
Individual finiteness on the stated test class gives it on all injective inputs by taking \(H\) large enough for each input.

To include kernels in either converse, finiteness on all injective inputs already implies the complex strong Atiyah assertion on the entire torsion-free class by the conditional injective example of [C1114](Yin_C_A1114_v1.md#statement).
Thus every integral submatrix has integer regular rank, padding by zeros for rectangles if necessary.
If an input has rank \(s>0\), select \(s\) columns spanning its closed image by retaining each column that increases the rank.
The increase at each such step is one by integrality, and a skipped column lies in the preceding closed image by faithfulness of the trace.
Apply the same procedure to the adjoint of the selected matrix to select \(s\) rows.
The resulting square is injective with unchanged rank and no increase of size or coefficient sum.
Its upper singular counts at every positive threshold are no larger than the original ones by [C2423 (5)](Yin_C_A2423_v1.md#singular-counts), which uses no sign hypothesis for this count comparison.
Both positive spectral measures have mass \(s\), so integrating bounded truncations of the increasing logarithm and then passing to the limit gives a lower bound for the original value by that of the square.
Rank zero gives zero logarithm directly.
In converting explicit bounds one may take maxima over the finite ranges of sizes and integer coefficient sums, with zero also included as a bound for the empty case.

The finiteness statement controls coefficient tuples and does not limit the group relations on the remaining labels.
It therefore supplies no lower bound for the surviving fixed templates.
On 30 December 2026 UTC the search covered the local rank tests, the free comparisons of C2540 and C1815, the lattice flags of C692, the operator scaling and capacity records of Gur04, GGOW20 and MS24, and the same public project search as for C2540.
I also searched for bounds on integral matrix tuples under operator scaling, arithmetic finiteness for quiver representations, lattice slopes and extensions of the Wong sequences.
The [inverse image iteration](../audits/literature/IKQS13/Yin_U001.md#ikqs13-u001) is used for comparison only.
The size proof uses the absolute capacity bound across varying dimensions, including the bounded indices in (4) and (8) and the summability in (6).

## Current assessment

[Selected decision](#decision-reviewed-finite-tuples)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:12 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finiteness and computably bounded sizes and coefficients at bounded ordinary capacity under (1), the injective reduction (10) across all groups, and the two equivalences for torsion-free groups. |
| argument | [Argument](#argument) | Real scaling, flags of lattices, choice of signs, volume loss on paths, both cases for the kernel, bounded recursion and use of the injective comparison. |
| dependency | [C2540](Yin_C_A2540_v1.md#decision-reviewed-capacity-gap) | Energy identity, free comparison, sign tests, integral capacity gap and the reduction on rational flags. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | The rational flag and its stable lattice quotients. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Failure of complex strong Atiyah on the torsion-free class gives an injective integral counterexample in that class. |
| dependency | [C2423](Yin_C_A2423_v1.md#decision-reviewed-fourier-restriction) | Contraction of upper singular counts by coordinate compression, in the proof of (5). |
| support | [IKQS13 U001](../audits/literature/IKQS13/Yin_U001.md#ikqs13-u001) | The second Wong sequence for comparison with the inverse step. |

### Decision reviewed-finite-tuples

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:16 |
| status | proved |
| reason | I accept the bounds and the reduction to capacity on injective inputs. On returning to the integral bases the temporary signs from the norm calculation are undone, as made explicit in the text and checked in R2520. The number of surviving labels is bounded, but the relations between them are unrestricted. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Finiteness and computably bounded sizes and coefficients at bounded ordinary capacity under (1), the injective reduction (10) across all groups, and the two equivalences for torsion-free groups. |
| argument | [Argument](#argument) | Real scaling, flags of lattices, choice of signs, volume loss on paths, both cases for the kernel, bounded recursion and use of the injective comparison. |
| dependency | [C2540](Yin_C_A2540_v1.md#decision-reviewed-capacity-gap) | Energy identity, free comparison, sign tests, integral capacity gap and the reduction on rational flags. |
| dependency | [C692](Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | The rational flag and its stable lattice quotients. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Failure of complex strong Atiyah on the torsion-free class gives an injective integral counterexample in that class. |
| dependency | [C2423](Yin_C_A2423_v1.md#decision-reviewed-fourier-restriction) | Contraction of upper singular counts by coordinate compression, in the proof of (5). |
| support | [IKQS13 U001](../audits/literature/IKQS13/Yin_U001.md#ikqs13-u001) | The second Wong sequence for comparison with the inverse step. |
| review | [R2520](../audits/reviews/Yin_R_A2520_v1.md#finding) | Independent review of the entire statement and argument, including effective bounds, the singular case, restoration of signs, (10) and the two equivalences. |
