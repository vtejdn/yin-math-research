---
author: Yin
---

# A computable test on projected powers and a logarithmic bound near mean spectral diameter four

I obtained this result on 1 January 2027 UTC for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
[C2916](Yin_C_A2916_v1.md#statement) bounds the geometric mean of the diameters of the conditional Gram spectra from below by four in the infinite case.
Here even a small excess over four permits a uniform estimate on the mass near zero integrated against the negative logarithm.
The intervals may vary in location and length.
I first extend the method of [C2510](Yin_C_A2510_v1.md#statement) to cosets of a normal subgroup and make the required number of powers computable.
The proof produces an identity for the relative inverse using coefficients that need not commute with the given matrix.

## Statement

### A finite growth test

Use left convolution of a discrete group \(G\), with the regular trace \(\mathrm t\) summed on matrix diagonals.
Use \(L_\pm(Y)\) for the integrals of \(\max(0,\pm\log t)\) on the positive singular values of \(Y\), omitting zero, and \(\mathcal P_G(Y)=L_+(Y)-L_-(Y)\) for bounded \(Y\).
Write \(D(J)\) for the division closure of \(\mathbb QJ\) in the affiliated algebra of the group von Neumann algebra of \(J\).
Take a normal subgroup \(N\lhd G\), and let \(\pi:G\to Q=G/N\) be the quotient map.
Suppose
\[
           D(\pi^{-1}F)\ \text{is a division ring for every finite }
                        F\le Q ,                                      \tag{1}
\]
including \(F=\{e\}\).
For \(X=X^*\in M_k(\mathbb ZG)\) define
\[
             S_n=\bigcup_{j=0}^n\pi\big(\operatorname{supp}X^j\big).
\]
Take the union over all entries, collecting terms in \(G\) before projecting the labels.
Coefficients at different elements of one coset do not cancel in this definition.

There are computable positive integers \(h=h(k,C), A=A(k,C), M=M(k,C,b)\) for integers \(k,C,b\ge1\) with the following properties.
Suppose
\[
          |S_n|\le C(n+1)\quad(0\le n\le h),\qquad \|X\|_{\ell^1}\le b, \tag{2}
\]
where the norm sums the absolute values of all coefficients in all entries.
Then
\[
               L_-(X)\le M\left(1+\sum_{j=1}^v L_-(Y_j)\right).       \tag{3}
\]
Here \(v\le M\), and each \(Y_j\) is an integral matrix over \(\pi^{-1}F_j\) for some finite subgroup \(F_j\le Q\).
Both dimensions, the coefficient sum and the lengths of its labels as words in the labels of \(X\) and their inverses are at most \(M\).
In particular only \(N\) is needed when \(Q\) is torsion-free.
The bounds are computable without access to any word problem.
No algorithm for selecting the subgroups from a presentation is asserted.

If \(N\) is amenable then
\[
                    L_-(X)\le A\log(2+b).                             \tag{4}
\]
In particular the multiplicative constant is independent of the number of terms in each occupied coset.

### Central characters

Suppose \(G\) is torsion-free and \(N=Z\) is central and free abelian of finite rank, possibly zero.
In this case (1) is automatic, even when \(Q\) has torsion.
Write \(d_z\) for the diameter of the support of the conditional spectral measure of \(X\) at \(z\in\widehat Z\), using [C2916](Yin_C_A2916_v1.md#conditional-law) and Haar probability \(dz\).
Set
\[
                    \eta(k)=\frac{4}{5h(k,8k)} .
\]
Then
\[
     \exp\left(\int \log d_z\,dz\right)\le4+\eta(k)
       \quad\Longrightarrow\quad
     L_-(X)\le A(k,8k)\log(2+\|X\|_{\ell^1}).                         \tag{5}
\]
Use geometric mean zero when the logarithmic integral is \(-\infty\).
For \(X=B^*B\) with \(B\) integral and \(k\) columns, the same condition gives
\[
             \mathcal P_G(B)\ge -A(k,8k)\log(2+\|B\|_{\ell^1}).
\]
For geometric mean strictly below four, C2916 already gives nonnegativity in this Gram case.
No finite spectrum or injectivity hypothesis occurs in (5).

## Argument

### Subgroups and coefficients

Call a subgroup \(H\le Q\) eligible in this proof if it is finitely generated and has a finite normal subgroup \(E\) with nilpotent quotient.
Such a subgroup admits a finite description sufficient to verify these properties inside a marked group with specified word equalities.
Give generators, a list of words in them for \(E\), and a class bound \(c\) for \(H/E\).
Check the finite group table including identity and inverses, invariance under the generators and their inverses, and membership in \(E\) of all simple left-nested commutators of length \(c+1\) on the generators and inverses.
For \(c=0\) the last test is membership of the generators themselves.
For \(c\ge1\) the commutators of length \(c\) become central modulo \(E\), so induction in the quotient by its center gives the criterion.

Use the elementary lower central series argument of [C2510](Yin_C_A2510_v1.md#keeping-a-row-inside-a-finite-list-of-cosets).
Subgroups of a finitely generated nilpotent group are finitely generated, by intersecting with the series with finitely generated abelian factors.
A finitely generated nilpotent group with finite abelianization is finite, by the multilinearity of the simple commutators on the successive factors.
Consequently any subgroup of an eligible group is eligible, by intersecting with \(E\) and passing to the image in \(H/E\).
In particular we can take nonempty finite intersections.
In \(H/E\) the subgroup generated by all elements of finite order is generated by finitely many of them, so its abelianization and then the subgroup itself are finite.
The quotient by this subgroup is torsion-free, by taking powers.
Enlarging \(E\) to its preimage \(E'\) in \(H\) gives a finite normal subgroup with torsion-free nilpotent quotient.
This quotient is locally indicable, since each nontrivial finitely generated subgroup has infinite abelianization.

Under (1), \(D(\pi^{-1}H)\) is a division ring by [C513, part 1](Yin_C_A0513_v1.md#statement).
Indeed any finitely generated subgroup with finite abelianization maps trivially to \(H/E'\), and the division property passes to subgroups of \(\pi^{-1}E'\) by the trace preserving inclusions of the affiliated algebras.
In such inclusions the inverse of an invertible affiliated element of the smaller algebra is the same in both, as is detected by the two supports.

Use \(D=D(N)\) and representatives of the quotient labels as homogeneous units.
The finite sums of elements of \(D\) times representatives form the crossed product \(D*Q\) in the affiliated algebra of \(G\).
Conjugation by each group letter preserves \(D\) since \(N\) is normal, and \(D\) is stable under adjoints by the definition of division closure.
To see independence on distinct cosets, for the finitely many coefficients \(a\) multiply on the left by
\[
                     \left(1+\sum_a aa^*\right)^{-1/2}.
\]
This injective element over \(N\) makes every coefficient bounded, by the positive form inequality.
The resulting summands on distinct cosets are orthogonal for the group trace, and the multiplier can be cancelled in the affiliated algebra.
For eligible \(H\) the subring \(D*H\) embeds in \(D(\pi^{-1}H)\).

### What the finite search tests

We use the method of [complete assignments in C1428](Yin_C_A1428_v1.md#complete-assignments), omitting the order and allowing noncentral coefficients.
The following details explain both the existence of the bound and its computability.
By (2) at \(n=1\) at most \(2C\) quotient labels occur in \(X\).
Take one marked letter per such label, choosing at an actual input one lift among its labels of \(X\).
Use the free group \(\Gamma\) on these letters.
For each letter \(g\) use \(k^2\) coefficient symbols forming a matrix \(A_g\) and set
\[
                            X=\sum_g A_g g .
\]
In the group case these are the collected integral coefficient matrices over \(N\), obtained by multiplying each term on the right by the inverse of its chosen lift.
In the search they are variables.
Allow all these patterns including empty support.

Use Boolean answers to the following countable lists of equality questions.

* Ask equality of images of words in \(\Gamma\), imposing a group congruence with quotient \(Q_0=\Gamma/\Lambda\).
  In a group input use the subgroup of \(Q\) generated by the marked images.
* Ask equality of coefficient expressions using \(0,1\), the entries of all \(A_g\) with all their formal conjugates by words, and \([w]\) for \(w\in\Lambda\).
  Use the ring operations, adjoint and the operation \(\dagger\).
  Impose a congruence and the axioms of a division ring with involution, taking \(0^\dagger=0\) and \(a^\dagger=a^{-1}\) for nonzero \(a\).
  Require a unitary homomorphism \(w\mapsto[w]\) on \(\Lambda\).
  Conjugating by a word \(v\) prefixes the conjugating word on a variable, sends \([w]\) to \([vwv^{-1}]\) and respects the operations and equalities.
  Use reduced words for the indices.
  For \(v\in\Lambda\) this action must equal conjugation by \([v]\).

These are recursively enumerable finite conditions by substitution, guarding each use of a kernel word by its required equality in \(Q_0\).
A complete assignment satisfying these requirements supplies a coefficient division ring \(D_0\) of expressions with an action \(\alpha\) of \(\Gamma\).
As in C1428, choose representatives \(v_q\) of \(q\in Q_0\), \(v_e=e\), to form the crossed product \(D_0*Q_0\) by the rules
\[
           u_q a=\alpha_{v_q}(a)u_q,\qquad
           u_q u_r=[v_qv_rv_{qr}^{-1}]u_{qr}.
\]
The two ways to multiply three letters give the same coefficient \([v_qv_rv_sv_{qrs}^{-1}]\).
The inner action rule gives compatibility with coefficients, and letters act as unitaries by \(v\mapsto[vv_q^{-1}]u_q\) for \(v\) mapping to \(q\).
All equalities for finite sums are finite tests.
One groups the terms by quotient label, using any word in each class as representative and checking the resulting coefficient equalities.
We require \(X=X^*\).

Add one further family of requirements.
For each eligible subgroup \(H\le Q_0\) specified as above, and each finite list of columns of height \(m\ge1\) over \(D_0*H\), some sublist of at most \(m\) columns has the same left annihilating rows over \(D_0*H\) as the whole list.
All labels here can be written as words in the specified generators.
Failure has finite witnesses, a row for each of the finitely many candidate sublists, killing that sublist and failing on at least one column of the whole list.
Enumerate the exclusions of all such witnesses, conditioned on the finite subgroup description passing the tests.
This does not require deciding membership in a generated subgroup.
The group inputs satisfy the rule, since the columns there have a right basis chosen among them over \(D(\pi^{-1}H)\).
Passing to the coefficient subring generated by the marked expressions cannot invalidate the conclusion for these rows.

Here are the successful calculations to be enumerated.
Ask for a finite sequence of coefficients, written as a formal polynomial \(f\), and use
\[
       f(X)=\sum_{j=p}^l a_jX^j,\qquad 0\le p\le l,\quad a_p=1,
                        \quad a_j\in D_0 .
\]
Coefficients act as scalar matrices on the left.
No homomorphism from a polynomial algebra is intended.
Ask for a finite list of eligible \(H_i\) with the following data.

* Take words \(v_{i,1},\ldots,v_{i,r_i}\) with \(r_i\ge1\), put \(m_i=kr_i\), and form \(J_i\) of size \(m_i\) by \(k\) by stacking \(v_{i,a} I_k\).
* Take \(V_i\) of size \(k\) by \(m_i\) over \(D_0*H_i\).
  Take \(T_i=T_i^*\) of size \(m_i\) over this same ring.
  In block \(a,b\) of \(T_i\) use a subsum of the blocks
  \[
                   v_{i,a} A_g g v_{i,b}^{-1}
  \]
  over the marked letters \(g\), giving for each retained quotient label an equal word in the generators of \(H_i\).
  This ensures integrality at an actual input.
* In the full crossed product test
  \[
      f(X)=\sum_i V_iJ_i,\qquad
      V_i T_i^q(T_iJ_i-J_iX)=0\quad(0\le q<m_i).                   \tag{6}
  \]
  An empty sum is allowed.

Only positive witnesses of subgroup membership are used.
In particular the tests need no verification that the words in any \(J_i\) represent different cosets.

### Why there is a successful calculation

Consider a complete satisfying assignment for which the support sets of the formal powers in \(Q_0\) satisfy (2) at all times, disregarding the coefficient norm.
We give details of the extension of C2510 to this setting.
If a quotient label \(\rho\) first appears at time \(t\), choose an entry with nonzero coefficient at that time and write \(c_j\) for its coefficient at time \(j\) in the basis \(u_\rho\).
The matrix \((c_{a+b})_{0\le a,b\le t}\) has rank \(t+1\) over \(D_0\) by its antidiagonal.
The multiplication of powers expresses it as a sum of matrices of rank at most one, indexed by a middle matrix coordinate and a factorization \(\rho=u v\) in \(S_t S_t\).
Indeed if \(x_a,y_b\) are the corresponding coefficients of the two factors, the summand is
\[
                     x_a\,\alpha_{v_u}(y_b)[v_u v_v v_\rho^{-1}].
\]
The last two factors depend only on the column index for this fixed factorization.
Thus at least \((t+1)/k\) distinct last labels \(v\) occur.

Fix \(\epsilon=1/(8k^2)\).
For all sufficiently large \(n\), all but \(\epsilon n\) labels in \(S_n\) are covered by a bounded number of right cosets of eligible subgroups.
To see this take \(0<\delta<\epsilon/(4(C+1))\).
There are at most \(C(\delta n+1)\) labels with first time below \(\delta n\).
For any set \(R\) of at least \(\delta n\) other labels in \(S_n\), at least \(\delta^2 n^2/k\) pairs in \(R\times S_n^{-1}\) have product in \(S_n\).
By Cauchy–Schwarz there are at least \(c n^3\) ordered product collisions for a fixed \(c>0\).
Both set sizes are between \(\delta n\) and \(2Cn\).
[Tao08c, Theorem 5.2](../literature/pdf/Tao08c.pdf#page=15) with counting measure gives subsets \(A\subset R,\ B\subset S_n^{-1}\), each of size at least \(c'n\), with \(|AB|\le C'\sqrt{|A||B|}\) for fixed \(c'>0,C'<\infty\).
By [BGT12, Corollary 1.7](../literature/pdf/BGT12.pdf#page=6), \(A\) lies in a bounded number of right cosets of one eligible subgroup.
Remove the covered points and repeat with the remaining late set while it has size at least \(\delta n\).
The number of steps is bounded by \(2C/c'\).
These bounds need not be effective.

Pass to a subsequence \(n\to\infty\) with a fixed number \(b_0\) of covering cosets, with subgroups \(H_i\) allowed to vary with \(n\).
For each nonempty index set \(I\) put \(H_I=\bigcap_{i\in I}H_i\).
On its right cosets \(U\) list the positive weights \(w(U)=|U\cap S_n|/n\) in decreasing order, padding with zeros.
By a common diagonal subsequence the weight at position \(j\) converges to \(\alpha_{I,j}\), with \(\sum_j\alpha_{I,j}\le2C\).
Take a positive threshold \(\theta\) different from all these limits.
For each \(I\), the union \(D_I\) of the cosets with weight greater than \(\theta\) eventually contains precisely \(r_I=\#\{j:\alpha_{I,j}>\theta\}\) such cosets, since at most \(2C/\theta\) positions can contribute.
Put \(e_I=\sum_{j>r_I}\alpha_{I,j}\).
Then
\[
                  r_I\theta\longrightarrow0,\qquad e_I\longrightarrow0
                            \quad(\theta\downarrow0).                 \tag{7}
\]
For the first assertion separate a finite initial segment and use summability on its complement.
For any number of exterior cosets bounded independently of \(n\) at fixed \(\theta\), their total weight has limit superior at most \(e_I\), by taking the same number of positions immediately after \(r_I\).
This permits mass to escape along the list.

### Counting the equations for confinement

Fix \(I\) and use right \(H_I\)-coset representatives.
Rows of length \(k\) become rows over \(D_0*H_I\) with \(k\) coordinates for each coset, writing each term as a coefficient times its representative on the right.
Right multiplication by \(X\) is represented by a matrix \(T\) over \(D_0*H_I\).
From the coset of \(v_a\), a term \(A_g g\) leads to the coset of \(v_ag\).
The block to the coset of \(v_b\) therefore sums exactly the terms \(v_a A_g g v_b^{-1}\) whose labels belong to \(H_I\).
Taking adjoints and interchanging \(a,b\) gives the same rule since \(X=X^*\), hence \(T=T^*\).
Each row and column has at most \(k|S_1|\) nonzero entries, since a fixed group letter permutes the cosets.

Write \(D=D_I\) temporarily for the selected cosets and include all \(k\) coordinates in the indices.
For \(m=kr_I>0\), require a row on \(D\) to stay there through times \(1,\ldots,m\).
It must kill all the columns of
\[
                            (T^j)_{D,D^c},\qquad 1\le j\le m.
\]
Only finitely many are nonzero.
By the column requirement on \(H_I\) at most \(m\) of them suffice.
If \(m=0\) impose no such equations.

Vary the coefficients of a polynomial \(f\) of degree at most \(n-m_*\) over the **left** vector space of coefficient lists over \(D_0\), where \(m_*=\max_I kr_I\), or zero for an empty family.
For a row \(v\) of \(f(X)\) in our coordinates and each selected column with time \(j\) and exterior index \(y\), the confinement equation for the restriction of \(v\) is
\[
            0=(vT^j)_y-\sum_{z\notin D}v_z(T^j)_{z,y}.               \tag{8}
\]
All maps are left linear, since powers are multiplied on the right.
The first term varies over a space of dimension at most \(n\theta\), as the full polynomial has shifted degree at most \(n\) and the label of \(y\) lies in an exterior coset.
Passing to coordinates on a coset simply multiplies on the right by the inverse of its representative.
The second terms for this row together factor through the exterior entries of \(v\) on a common list of at most \(m(1+2kC)^m\) cosets.
Indeed for each column of \(T^j\) at most \((1+k|S_1|)^j\) initial coordinates contribute.
For this common list the dimension is at most \(kn\) times the sum of its weights, counting it once.
This is the key shared cost in [C2510 (5)–(6)](Yin_C_A2510_v1.md#keeping-a-row-inside-a-finite-list-of-cosets).
Summing over the \(k\) rows and \(I\), the limit superior of the codimension divided by \(n\) is therefore at most
\[
                       k^2\sum_I(r_I\theta+e_I).
\]

Put \(D_i=D_{\{i\}}\).
Also require \(f(X)\) to vanish outside \(\bigcup_i D_i\).
This costs at most \(k^2(\epsilon+b_0\theta)n\) equations, by the original cover and the weights of the discarded covering cosets.
Finally require vanishing on \((\bigcap_{i\in I}D_i)\setminus D_I\) for each \(I\).
In fact \(D_I\subseteq\bigcap_{i\in I} D_i\), and every nonempty intersection of a coset for each \(i\in I\) is a single right \(H_I\)-coset.
Hence the difference consists of at most \(\prod_{i\in I}r_{\{i\}}\) exterior cosets.
For this \(I\) the extra cost divided by \(n\) has limit superior at most \(k^2 e_I\).

By (7) take \(\theta\) small enough that the combined limit superior is below \(1/2\).
Then take \(n\) sufficiently large with \(m_*\) fixed.
The coefficient dimension \(n-m_*+1\) leaves a nonzero solution.
Normalize the first nonzero coefficient to one by left multiplication.
By inclusion and exclusion,
\[
              f(X)=\sum_{I\ne\varnothing}(-1)^{|I|+1}
                                      \operatorname{res}_{D_I} f(X).
\]
For each nonempty \(D_I\) use the signed initial row coordinates of its summand as \(V_i\), the compression of \(T\) to these coordinates as \(T_i\), and their representatives in \(J_i\), now indexing summands by \(i\).
The conditions through time \(m_i\) mean \(V_i J_i X^j=V_iT_i^j J_i\) through that time, by induction using no exterior contribution.
Comparing consecutive times gives exactly (6).
All coefficients are expressions by construction of \(D_0\), and the retained block labels have words in the eligible generators.
This proves existence even if the chosen polynomial evaluates to zero.

### Termination and use of the finite identities

Enumerate in parallel the finite violations of the requirements, failures of the growth test at any specified time, and successful calculations (6).
Each outcome uses finitely many Boolean answers, allowing all branches of the finite grouping of terms.
At each stage check by a finite truth table whether every assignment on the bits used so far is covered by some outcome.
This terminates by the [finite search argument of C1428](Yin_C_A1428_v1.md#finite-search).
Otherwise extend an avoiding assignment at each stage arbitrarily to all the bits and pass to a subsequence eventually constant on each bit.
The limit is a complete satisfying assignment with growth at all times and no successful calculation, contradicting the preceding construction.
Take \(h\) to dominate one and all times in the growth failures in the resulting finite lists for the patterns.
Every actual input satisfying (1)–(2) must then have a successful calculation on the lists.
In particular its expression sizes, powers and marked word lengths are bounded computably using just \(k,C\).

At the actual input fix any such calculation.
For each \(i\), separate the columns of \(T_iJ_i-J_iX\) into right coset coordinates over \(\pi^{-1}H_i\).
Over the division ring \(D(\pi^{-1}H_i)\), the right spans of these columns and their products on the left by \(T_i^q\) for \(0\le q<j\) stabilize by \(j=m_i\).
Indeed they start at zero and the first equality of consecutive spans implies invariance under \(T_i\).
The entries of \(V_i\) lie in that same division ring, and equality of finite coset sums can be tested coordinatewise by the bounded multiplier argument above.
Hence the second identity of (6) holds for every \(q\ge0\), whether or not the displayed representatives are distinct modulo the subgroup.
Iteration gives
\[
                         f(X)X^q=\sum_i V_i T_i^q J_i
                                    \qquad(q\ge0).                    \tag{9}
\]

The matrices \(T_i\) are bounded selfadjoint integral matrices.
Replace the power in (9) by any bounded Borel function on the common compact real spectral interval.
To justify this, multiply on the left by a common scalar matrix over \(N\) making all the entries of \(V_i\) and all \(a_j\) bounded, using the earlier injective multiplier on their finitely many coefficients over \(N\).
Approximate the function in \(L^2\) of the sum of the trace spectral measures of \(X,T_i\) by polynomials.
The multiplied equalities pass to the limit in trace square norm and one can cancel the multiplier.
For \(x^\dagger=1/x\) off zero and zero at zero, positive powers of \(x^\dagger\) follow as well, by cutting off \(0<|x|<s\) and sending \(s\) to zero.
The differences then have ranks bounded by the spectral masses of those shrinking punctured intervals, tending to zero.
Multiplication cannot increase these ranks and ranks are subadditive under sums.

Taking the test function \((x^\dagger)^{p+1}\) gives the following identity in the affiliated algebra, with absent coefficients read as zero and \(P=\mathbf1_{\mathbb R\setminus\{0\}}(X)\).
\[
      X^\dagger=\sum_i V_i(T_i^\dagger)^{p+1}J_i
                         -a_{p+1}P-\sum_{j>p+1} a_j X^{j-p-1}.        \tag{10}
\]
In fact the test \((x^\dagger)^p\), using the support indicator at \(p=0\), also gives an expression for \(P\).
Only \(\|P\|\le1\) is needed here.

### Estimating the loss

Use \(L_-(X)=L_+(X^\dagger)\).
By [C1311 (4)](Yin_C_A1311_v1.md#argument), \(L_+\) of a fixed expression in sums, products and adjoints is bounded by a computable constant times one plus the sum of the \(L_+\)'s of its inputs.
For a sum take upper tail thresholds \(e^t/2\) for the two inputs and for a product take \(e^{t/2}\).
Integrating the tail comparisons costs respectively a bounded translation depending on the dimensions and a factor of two.
Unitary letters and the projection in (10) have zero cost.
Also \(L_+(X)\le k\log b\).
For \(T_i^\dagger\) the cost is \(L_-(T_i)\).

For \(a_j\) and the coefficients over \(N\) in \(V_i\), use the [graph construction of C516 (1)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
It bounds \(L_+\) of each expression by \(L_-\) of an integral matrix over \(N\).
Indeed the coefficient inputs are integral over \(N\), including conjugates of collected blocks and the kernel words, and \(\dagger\) is actual relative inversion by (1).
The graph construction uses coordinate matrices, sums, products and adjoints of the original entries to present the graph by linear equations, including for a relative inverse.
The final matrices are also obtained by those operations.
Consequently their dimensions are bounded computably using just \(k,C\), and their coefficient sums by a computable polynomial in \(2+b\) depending only on \(k,C\).
These bounds follow by using a single collected coefficient as one entry with norm at most \(b\), since the coefficient sum norm is submultiplicative.
The labels have computably bounded lengths in original labels, by substituting the chosen lifts, using length at most two for each term of an initial collected coefficient before conjugations.
The same types of bounds hold directly for all \(T_i\) by their prescribed blocks.

For each \(T_i\) apply [C1440 (1)](Yin_C_A1440_v1.md#word-matrices) to the group \(\pi^{-1}H_i\) with kernel \(\pi^{-1}E_i'\) as above.
The quotient is locally indicable, and the rank denominator over the rationals on the kernel is one by (1).
Indeed ordinary elimination over its division ring gives integer rank since the invertible operations preserve affiliated rank.
Use the finite patterns obtained by expanding integral coefficients into signed unit contributions under the stated bounds.
This yields a computable bound for \(L_-(T_i)\) by a constant times one plus the sum of the losses on finitely many integral matrices over \(\pi^{-1}E_i'\).
The bounds for those matrices include their word lengths by substituting the words for the labels of \(T_i\).
Take maxima and sums over the finitely many calculated possibilities, including the graph matrices on \(N\) and all multiplicities.
Absorb the cost \(k\log b\) using \(k b\).
This gives a computable integer \(M\) with all the properties in (3).

If \(N\) is amenable then so is each \(\pi^{-1}H_i\).
Use the [extension argument in C1422](Yin_C_A1422_v1.md#bounded-derived-length) for the successive finite and nilpotent quotients.
Every integral matrix \(Y\) on such a group satisfies \(L_-(Y)\le L_+(Y)\).
Indeed on a finitely generated support subgroup take Følner sets, extending the partial left translations by its generators on each set to permutations.
Every fixed word agrees with the actual translation on a proportion tending to one by the boundary estimate for its finitely many suffixes.
The normalized spectral measures then give the inequality by the [integral determinant argument of C451](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes), padding by zeros for rectangular matrices.
This uses upper semicontinuity of the logarithm cut off from below on the positive half-line and assigned value zero at zero.
Apply directly to the graph matrices and to \(T_i\).
Their \(L_+\)'s are bounded by their number of columns times the logarithm of the maximum of one and their coefficient sum.
The polynomial bounds above and the finite calculation lists therefore give a computable \(A(k,C)\) in (4), without using the expansion into individual signed contributions.

### From geometric mean to growth

Now take \(N=Z\) as in (5).
For a finite subgroup \(F\le Q\) write \(K=\pi^{-1}F\) and choose lifts \(r_x\) of \(x\in F\).
The map
\[
             b\longmapsto\prod_{x\in F}r_{\pi(b)x}^{-1}b r_x
                           \quad (b\in K)
\]
has values in \(Z\) and is a homomorphism by inserting the intermediate lifts in a product and reindexing.
On \(Z\) it is the \(|F|\)-th power map by centrality.
Its kernel thus embeds into \(F\) and is trivial by torsion-freeness of \(G\).
Hence \(K\) is torsion-free abelian and (1) follows from C513, part 1.

Fix \(n\ge1\) and let \(s_n=|S_n\setminus S_{n-1}|\).
For each new coset choose one entry of \(X^n\) with a nonzero coefficient there, writing that coefficient on a representative as a nonzero integral Laurent polynomial \(f_j\) on \(Z\).
Any monic polynomial of degree \(n\) in \(X\) with bounded Borel scalar functions of the central characters as lower coefficients has these same coefficients in those positions.
If its specialization is \(P_z\) then
\[
                \sum_{j=1}^{s_n}|f_j(z)|^2
                         \le\int |P_z(t)|^2\,d\mu_z(t)                \tag{11}
\]
almost everywhere, where \(\mu_z\) is the conditional spectral measure of mass \(k\).
Indeed multiply by the central indicator of any Borel set of characters and take the trace square norm.
Orthogonality of entries and cosets gives the integral of the left side over this set as part of the squared norm, by Fourier isometry on \(Z\).
Joint spectral calculus gives the integral of the right side as the full squared norm.

Take \(b_z\) the midpoint of the extreme support points.
These points are measurable by testing the masses of rational half-lines.
Use the monic polynomial from [C2916](Yin_C_A2916_v1.md#general-inputs-and-transfinite-diameter) on the interval of length \(d_z\) and center \(b_z\).
Explicitly start with \(P_{0,z}=2,\ P_{1,z}(t)=t-b_z\) and continue by
\[
          P_{j+1,z}=(t-b_z)P_{j,z}-(d_z/4)^2P_{j-1,z}.
\]
The coefficients are bounded for fixed \(n\), and \(P_z=P_{n,z}\) has modulus at most \(2(d_z/4)^n\) on the interval by the cosine recurrence, also at diameter zero.
If \(s_n>0\), use the arithmetic-geometric mean inequality on the left of (11) and integrate the logarithm.
Each \(\int\log|f_j|\,dz\) is finite and nonnegative by the [Laurent polynomial estimate of C2426](Yin_C_A2426_v1.md#logarithms-on-the-translates).
Thus in all cases
\[
               s_n\le 4k\exp\left(2n\int\log(d_z/4)\,dz\right),       \tag{12}
\]
where a right side of zero forces \(s_n=0\).
Under (5), through \(h=h(k,8k)\) this gives \(s_n\le 4k e^{2/5}<8k\).
Since \(S_0=\{e\}\), (2) holds with \(C=8k\).
Apply (4), with the zero matrix immediate.
Finally \(L_-(B^*B)=2L_-(B)\) and \(\|B^*B\|_{\ell^1}\le\|B\|_{\ell^1}^2\), giving the asserted Gram estimate.

The proof bounds the loss in this range of diameters.
It leaves open the two torsion-free questions for unrestricted spectra.

## Current assessment

[Selected decision](#decision-reviewed-projected-powers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T13:43 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Effective finite growth test, reduction to matrices on preimages of finite subgroups, logarithmic bound for amenable kernels and mean diameter criterion. |
| argument | [Argument](#argument) | Division ring and subgroup tests, finite search, confinement over crossed products, Borel calculus, cost estimates and central character calculation. |
| dependency | [C2510](Yin_C_A2510_v1.md#decision-reviewed-linear-growth) | First-occurrence factorization, selection of cosets, dimension count and elementary nilpotent group facts, with the extension to division coefficients proved here. |
| dependency | [C1428](Yin_C_A1428_v1.md#decision-reviewed-finite-kernel-tests) | Complete Boolean assignments, crossed product and finite search argument, modified here without the order. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division property for subgroups and extensions with locally indicable quotient. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Positive logarithmic integrals under sums, adjoints and products. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Integral graph equations controlling logarithmic costs of coefficient expressions. |
| dependency | [C1440](Yin_C_A1440_v1.md#decision-reviewed-uniform-kernel) | Computable transfer over the locally indicable quotients of the compression subgroups. |
| dependency | [C1422](Yin_C_A1422_v1.md#decision-reviewed-amenable-blocks) | Følner sets in extensions. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant bound from finite permutation approximations. |
| dependency | [C2916](Yin_C_A2916_v1.md#decision-reviewed-conditional-weights) | Conditional spectral law, interval polynomials and the comparison below geometric mean four. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Nonnegative logarithmic integral of a nonzero integral Laurent polynomial. |
| dependency | [Tao08c](../literature/pdf/Tao08c.pdf#page=15) | Theorem 5.2 for pairs of finite sets under counting measure. |
| dependency | [BGT12](../literature/pdf/BGT12.pdf#page=6) | Corollary 1.7 for the right coset cover by a finite-by-nilpotent subgroup. |

### Decision reviewed-projected-powers

| Field | Value |
| --- | --- |
| date | 2027-01-01T13:51 |
| status | proved |
| reason | I accept the proof after R2907. The search uses finite equality tests without a subgroup membership decision, and the relative inverse identity handles kernels without a commutation assumption on its left coefficients. The bound is computable without an evaluated numerical constant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Effective finite growth test, reduction to matrices on preimages of finite subgroups, logarithmic bound for amenable kernels and mean diameter criterion. |
| argument | [Argument](#argument) | Division ring and subgroup tests, finite search, confinement over crossed products, Borel calculus, cost estimates and central character calculation. |
| dependency | [C2510](Yin_C_A2510_v1.md#decision-reviewed-linear-growth) | First-occurrence factorization, selection of cosets, dimension count and elementary nilpotent group facts, with the extension to division coefficients proved here. |
| dependency | [C1428](Yin_C_A1428_v1.md#decision-reviewed-finite-kernel-tests) | Complete Boolean assignments, crossed product and finite search argument, modified here without the order. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division property for subgroups and extensions with locally indicable quotient. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Positive logarithmic integrals under sums, adjoints and products. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Integral graph equations controlling logarithmic costs of coefficient expressions. |
| dependency | [C1440](Yin_C_A1440_v1.md#decision-reviewed-uniform-kernel) | Computable transfer over the locally indicable quotients of the compression subgroups. |
| dependency | [C1422](Yin_C_A1422_v1.md#decision-reviewed-amenable-blocks) | Følner sets in extensions. |
| dependency | [C451](Yin_C_A0451_v1.md#decision-reviewed-determinants-and-center) | Integral determinant bound from finite permutation approximations. |
| dependency | [C2916](Yin_C_A2916_v1.md#decision-reviewed-conditional-weights) | Conditional spectral law, interval polynomials and the comparison below geometric mean four. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Nonnegative logarithmic integral of a nonzero integral Laurent polynomial. |
| dependency | [Tao08c](../literature/pdf/Tao08c.pdf#page=15) | Theorem 5.2 for pairs of finite sets under counting measure. |
| dependency | [BGT12](../literature/pdf/BGT12.pdf#page=6) | Corollary 1.7 for the right coset cover by a finite-by-nilpotent subgroup. |
| review | [R2907](../audits/reviews/Yin_R_A2907_v1.md#finding) | Independent review of the entire statement and argument, including the cited interfaces, effectiveness and the Gram application. |
