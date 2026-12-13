---
author: Yin
---

# Twisted polynomial coefficients and rank limits in at most four variables at a time

## Statement

### The polynomial ring

Let \(Q\) be torsion-free and sofic and satisfy complex strong Atiyah, and let \(V\) be a finite-dimensional complex representation of \(Q\).
Write \(D:=D(Q)\) for the division closure of \(\mathbb C Q\) in the affiliated algebra of the group von Neumann algebra.
Use left multiplication on columns, and write the elements of the polynomial extension with coefficients on the right.
Thus its group-algebra part has the rule
\[
             (f g)(p h)=f\,\rho(g)(p)\,gh
             \qquad (f,p\in\operatorname{Sym}V,\ g,h\in Q),
\]
where \(\rho\) also denotes the induced action on polynomials.

The conclusions below hold when \(V\) has a \(Q\)-invariant filtration with every successive quotient of dimension at most four.
More generally each successive quotient may embed equivariantly into a finite direct sum of tensor products whose individual factors have dimension at most four or finite image.
For each \(j\ge0\), use the extension to \(D\) of the homomorphism
\[
      g\longmapsto\operatorname{Sym}^j\rho(g)\otimes g
\]
fixing the complex scalars, written \(\Phi_j\).
This extension exists and is unique.
Define \(S_D(V)=\operatorname{Sym}(V)\otimes_{\mathbb C}D\) with the usual products within the factors and with
\[
       a v^\beta=\sum_{|\gamma|=j} v^\gamma
                               \Phi_j(a)_{\gamma\beta}
               \qquad(a\in D,\quad |\beta|=j),
\]
in any monomial basis.
The product is associative and independent of basis.
The ring \(\operatorname{Sym}(V)\rtimes Q\) is a domain.
The extension with all coefficients in \(D\) is also a domain and admits a division ring of right fractions.
For every fixed rectangular matrix over the extension, use the [finite models](#finite-models-over-fields-of-growing-characteristic) for a finite selection containing its coefficients, expressions and the representation data of the proof.
Their normalized generic ranks converge to the rank over that division ring.
The assertion about fractions concerns these polynomial rings, with no identification of the fraction ring as the affiliated division closure of a group extension.

The [zero-divisor task](../tasks/Yin_T_A0002_v1.md#contract) concerns arbitrary torsion-free groups.
This result addresses the graded ring when the indicated polynomial action occurs.
The [finite-action argument](Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action) uses a finite-index division ring.
Here there is no bound on the size of the acting image.
We use ordinary commutative polynomial rings in finite models and do not assume that the polynomial ring over \(D\) is Noetherian.

### A rank lemma for ordinary polynomial matrices

For \(1\le r\le4\), let \(R_i:=k_i[z_1,\ldots,z_r]\) over arbitrary fields \(k_i\).
Let \(N_i\) be positive integers.
Fix nonnegative integers \(A,B\) and a positive degree \(m\).
Let \(X_i\) be an \(A N_i\)-by-\(B N_i\) matrix of homogeneous forms of degree \(m\) over \(R_i\).
Denote by \(h_n:=\binom{n+r-1}{r-1}\) the dimension of forms of degree \(n\ge0\), and set \(h_n:=0\) for \(n<0\).

Suppose that, for every fixed \(n\ge0\), the rank of the multiplication map
\[
   (R_i)_{n-m}^{B N_i}\ \xrightarrow{X_i}\ (R_i)_n^{A N_i},
\]
divided by \(N_i\), has an integer limit.
Then
\[
        \alpha_i:=\frac{\operatorname{rank}_{k_i(z)} X_i}{N_i}
\]
has an integer limit as well.

## Argument

### From generic rank to the Hilbert function

Write \(H_i(n)\) for the dimension of the degree \(n\) piece of the cokernel divided by \(N_i\), and \(H(n):=\lim_i H_i(n)\).
Both functions are zero at negative degrees.
Selecting \(\alpha_i N_i\) independent columns over the rational function field gives an injective restriction of the multiplication map to the corresponding summands.
Selecting the same number of independent rows gives a coordinate projection injective on the image, since those rows span the row space over that field.
Consequently
\[
       \alpha_i h_{n-m}\le A h_n-H_i(n)\le\alpha_i h_n.
       \tag{1}
\]
As \(h_{n-m}/h_n\rightarrow1\), every cluster point of \(\alpha_i\) gives the same limit for \(A-H(n)/h_n\).
In particular \(\alpha_i\) converges to some \(\alpha\), and \(H(n)/h_n\rightarrow A-\alpha\).

### Pure diagrams and escaping degrees

Use [Boij–Söderberg, arXiv:0803.1645v1, Section 2, pp. 2–3, Definition 1](../literature/pdf/BS12--arxiv-v1.pdf#page=2) and [Theorem 2, p. 10](../literature/pdf/BS12--arxiv-v1.pdf#page=10).
We use the positive decomposition for arbitrary finitely generated graded modules over a standard graded polynomial ring over a field.
The source allows arbitrary characteristic and modules of arbitrary codimension.
Only existence and positivity of the decomposition are needed.
In the present cokernel all minimal generators have degree zero.
All minimal first relations, if any, have degree \(m\), since the columns generate the relation module in that single degree.
Thus positivity permits only degrees
\[
           d=(0)\quad\text{or}\quad d=(0,m,d_2,\ldots,d_s),
           \qquad 1\le s\le r,\qquad 0<m<d_2<\cdots<d_s.
\]
At \(s=1\) the sequence ends at \(m\).
The normalized pure Betti numbers are
\[
           b_0(d):=1,\qquad
           b_j(d):=\prod_{1\le\ell\le s,\ \ell\ne j}
                        \frac{d_\ell}{|d_\ell-d_j|}
           \quad(1\le j\le s).
\]
Put \(\Delta H(n):=H(n)-H(n-1)\) and
\[
            F_d(n):=\sum_{j:\,d_j\le n}(-1)^j b_j(d).
\]
The Hilbert series formula on p. 2 of the source shows that \(\Delta^{r-1}H_i(n)\) is a positive combination of \(F_d(n)\) with total weight \(A\).
Indeed the normalized Betti table is decomposed after division by \(N_i\), and the entry in degree zero and column zero is \(A\).
The zero module gives the empty combination.
For \(s\ge1\) the complete alternating sum is zero.
For example, the interpolation weights at zero for the nodes \(m,d_2,\ldots,d_s\) are \((-1)^{j-1}b_j(d)\), and applying them to the constant polynomial gives one.

Pad the degree lists to length \(r+1\) with \(\infty\), and regard \(\infty\) as the limit of arbitrarily large positive integers.
The set of allowed lists with these truncations is compact.
For each fixed \(n\), \(F_d(n)\) is continuous on this set.
Indeed an index escaping to infinity contributes no term of its own for bounded \(n\), and its factors in each remaining term tend to one.
Pass to a subsequence so that the weights converge weakly to a measure \(\mu\) of mass \(A\).
Concretely, one can take a diagonal subsequence along which the masses of all sets with any given finite prefix converge.
Assign to each terminating prefix its limiting prefix mass minus the sum of the limiting masses for all possible finite next entries.
These nonnegative masses add to \(A\) by telescoping over the finitely many levels.
This gives convergence for every fixed \(F_d(n)\), since truncating all degrees greater than \(L>2n\) changes that function uniformly by \(O_{n,r}(1/L)\) and produces a function on finitely many prefixes.
It follows that
\[
              \Delta^{r-1} H(n)=\int F_d(n)\,d\mu(d).
              \tag{2}
\]

### The four-variable estimate

For every nonfree list \(d\ne(0)\), \(F_d(n)\) is eventually zero.
We claim that for \(M\ge0\)
\[
                 \sum_{n=0}^M |F_d(n)|\le C_m(M+1)
                 \tag{3}
\]
uniformly over all such lists.
Before the second positive degree the estimate follows from \(b_1\le(m+1)^3\).
For \(s=1,2\) this suffices, using vanishing at and after the last degree.

When \(s\ge3\), write \(a:=d_2,\ b:=d_3\) and, for \(s=4\), \(c:=d_4\).
On \(a\le n<b\) the extra term satisfies
\[
          b_2=\frac{m}{a-m}\frac{b}{b-a}
                  \begin{cases}
                    1 & (s=3),\\
                    c/(c-a) & (s=4)
                  \end{cases}
            \ \le C_m\,\frac{b}{b-a},
\]
since \(c/(c-a)\le a+1\) and \((a+1)/(a-m)\le m+2\).
For \(b\le2(M+1)\), summing over at most \(b-a\) places gives the required bound.
Otherwise the interval can contribute only if \(a\le M\), and then \(b/(b-a)<2\).
For \(s=4\) and \(b\le n<c\), the complete alternating sum gives \(|F_d(n)|=b_4\).
In this case
\[
             (c-b)b_4=\frac{m}{c-m}\frac{a}{c-a}b
                      \le m(m+1)b.
\]
If this interval contributes then \(b\le M\).
This proves (3) in all cases.

Put \(w:=\mu(\{(0)\})\).
For each nonfree list the left side of (3) divided by \(M+1\) tends to zero.
By (2), (3) and bounded convergence,
\[
      \frac{1}{M+1}\sum_{n=0}^M|\Delta^{r-1}H(n)-w|
              \ \longrightarrow\ 0.
              \tag{4}
\]
Since each \(H(n)\) is an integer, its differences are integers, so the distance of \(w\) from the integers is zero.
Also \(H(n)/h_n\rightarrow w\).
For \(r=1\) this follows by (1) and taking averages in (4).
For \(r\ge2\) sum the differences back using
\[
       H(n)-w h_n
          =\sum_{j=0}^n\binom{n-j+r-2}{r-2}
                       \big(\Delta^{r-1}H(j)-w\big).
\]
The absolute value is bounded by \(O_r((n+1)^{r-2})\,o(n+1)\).
Thus \(\alpha=A-w\) is an integer, proving the rank lemma.

The bound (3) itself fails at \(r=5\).
For the list \((0,1,a,a+1,a+2,a+3)\) we have
\(b_2=(a+1)(a+2)(a+3)/(6(a-1))\), while \(b_1\) stays bounded.
Already the term at \(n=M=a\) makes the normalized absolute sum unbounded.
This tests the specific estimate and leaves the five-variable conclusion open.

### Finite models over fields of growing characteristic

For each finite argument work in a finitely generated subgroup of \(Q\) containing all group elements used, including those in rational expressions.
We continue to write \(Q\) for this subgroup.
Soficity and the regular ranks of its matrices have the required subgroup conventions by [JZ19, Sections 1.1–1.4 and Theorem 1.3](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).
The construction uses the finite-image enlargement of [Boschheidgen–Jaikin-Zapirain, arXiv:2201.03268v2, Lemma 3.2 and Claims 3.3–3.5, pp. 4–6](../literature/pdf/BJZ24--arxiv-v2.pdf#page=4).
We give the rank comparison for all our finitely generated coefficient rings directly, so that one sequence of specializations works before the enlargement and for all fixed polynomial degrees.

### Uniform specialization for sparse matrices

Choose a finitely generated subring of \(\mathbb C\) containing the required complex scalars and all entries of the representation matrices of the generators and their inverses.
Enlarge it to a ring of the form
\[
             \mathcal A:=\mathbb Z[t_1,\ldots,t_u,1/f][\theta],
             \qquad f\in\mathbb Z[t_1,\ldots,t_u]\setminus\{0\},
\]
where the \(t_j\) are algebraically independent, \(\theta\) has monic minimal polynomial of degree \(e\) over \(\mathbb Q(t_1,\ldots,t_u)\), and its coefficients and inverse discriminant lie in the displayed localization.
Indeed select a maximal algebraically independent subset of the original field generators.
The remaining finite extension is separable in characteristic zero and a linear combination of its generators separates all its finitely many embeddings over the rational function field, since each pair excludes only a proper hyperplane.
Such a combination generates the extension.
Express the finitely many given elements in the power basis and include all required denominators in \(f\).
The ring \(\mathcal A\) is free over the localization on that basis by division by the monic polynomial.

For primes \(p_i\rightarrow\infty\), reduce first modulo \(p_i\), then successively specialize \(t_j\) to an element of degree at least \(p_i\) over the finite field already obtained.
Such elements exist in the algebraic closure, since elements of bounded degree form a finite set and the algebraic closure is infinite.
For all sufficiently large \(i\), \(f\) survives by its fixed coefficient list and degrees.
The specialized monic polynomial is separable by the discriminant condition.
Choose a finite splitting field \(k_i\) and any one root to obtain a homomorphism
\(\pi_i\colon\mathcal A\rightarrow k_i\).

Suppose that a family of matrices has at most \(C N\) rows and columns, entries from a fixed finite subset of \(\mathcal A\), and at most \(C\) nonzero entries per row.
With constants depending only on the fixed data, the uniform estimate in \(N\) is
\[
         0\le \operatorname{rank}_{\mathbb C} T
                    -\operatorname{rank}_{k_i}\pi_i(T)
            \le O(N/\log p_i)+O(N/p_i).
         \tag{5}
\]
To see this, represent each entry by multiplication on the power basis, then clear common denominators by one fixed power of \(f\).
The new matrix over \(\mathbb Z[t_1,\ldots,t_u]\) has rational-function rank \(e\operatorname{rank}_{\mathbb C}T\) by restriction of scalars.
Its row sums of coefficient absolute values and its entry degrees are uniformly bounded.
Every nonzero minor therefore has degree \(O(N)\) and coefficient absolute sum at most \(C_1^N\) for some fixed \(C_1>1\), by the determinant expansion and the product of the row sums.

At each reduction step take a nonzero minor of full current rank.
A rank drop of \(l\) forces this minor to be divisible by the \(l\)-th power of the reducing element.
For reduction modulo \(p_i\) use the local ring at the prime \((p_i)\).
For a subsequent specialization use the local ring at the minimal polynomial of the chosen value of \(t_j\) in the current polynomial ring, with the other variables still indeterminate.
These are prime elements, since adjoining the remaining indeterminates to a domain preserves that property.
Pivot on unit entries over the local ring until the remaining block vanishes modulo its maximal ideal.
The remaining square block has size at least \(l\), giving the asserted divisibility there and hence in the polynomial ring, since the denominator is prime to the reducing element.
At the first step the coefficient bound gives a drop of \(O(N/\log p_i)\).
At each later step the degree bound gives \(O(N/p_i)\), as the remaining degrees do not increase on specialization.
After splitting the monic polynomial, multiplication on the specialized power basis is a direct sum over its \(e\) roots, by polynomial interpolation.
No branch has rank exceeding the original complex rank, by vanishing of the larger minors.
Thus the loss on the chosen branch is bounded by the total loss, proving (5).
In particular no choice of the specializations depends on the later matrix sizes.

### Sofic models and polynomial multiplication

Let \(F\) be the free group on a finite generating set mapping onto \(Q\), with kernel \(K\).
Let \(\Omega_i\) be a sofic approximation by finite left \(F\)-sets.
Use
\[
       H_i:=\operatorname{im}(\pi_i\rho),\qquad
       Y_i:=\Omega_i\times H_i,\qquad
       N_i:=|Y_i|
\]
with diagonal action \(g(\omega,h)=(g\omega,\pi_i\rho(g)h)\).
We write the same letter for a word and its image where the meaning is unambiguous.
One may include extra representations in the joint image \(H_i\).
This is again a sofic approximation, since \(K\) acts trivially on the second factor and the fixed fraction of any other word is bounded by that on \(\Omega_i\).
For a fixed matrix over \(\mathcal A Q\), lift its finite supports to words and let them act by permutation matrices \(P_i(g)\) on columns indexed by \(Y_i\).
The complex ranks divided by \(N_i\) converge to the regular rank by [JZ19, Theorem 1.3](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions).
In the right-action convention of that theorem use \(y\cdot g:=g^{-1}y\).
The matrix acting on rows for this right action has entry \(1_{\{y'=g^{-1}y\}}\) at \((y,y')\), equal to the column-action entry \(1_{\{y=gy'\}}\) of \(P_i(g)\).
The same identification works for the regular action after indexing the usual right regular basis by inverses.
The column and row ranks agree since transposition is adjunction followed by complex conjugation, which preserves the diagonal trace and the regular rank.
The fixed finite supports give exactly the uniform sparsity and finite sets of entries needed in (5), even when some words coincide at a point.
Hence the same convergence holds over \(k_i\) after \(\pi_i\).

For a homogeneous polynomial \(f\) of degree \(m\) define the diagonal matrix
\[
       Z_i(f)_{(\omega,h),(\omega,h)}
            :=h^{-1}\cdot\pi_i(f)
            \quad\text{in } k_i[z_1,\ldots,z_r],
\]
where \(r:=\dim V\), a basis of \(V\) supplies the variables, and \(h\) acts through its component on \(V\).
The action notation extends multiplicatively to the symmetric algebra.
Define \(X_i\) for \(X=\sum_g f_g g\) by
\[
                       X_i:=\sum_g Z_i(f_g)P_i(g).
\]
Use the same construction entrywise for matrices.
Each \(P_i(g)\) conjugates \(Z_i(f)\) to \(Z_i(g\cdot f)\).
Relations between word lifts hold off a set of \(o(N_i)\) points for any fixed finite list of relations.
It follows that any fixed additive or multiplicative identity over this skew group ring holds in the model up to an error of rank \(o(N_i)\) over the rational function field.

On the copy of the degree \(j\) polynomials at \(y=(\omega,h)\), let \(U_{i,j}\) act by \(\operatorname{Sym}^j(h)\).
Conjugating multiplication from degree \(j\) to degree \(m+j\) by \(U_{i,m+j}\) on the output and \(U_{i,j}^{-1}\) on the input gives the model of the fixed group-ring matrix
\[
                   \sum_g \big(M_{f_g}\operatorname{Sym}^j\rho(g)\big)\otimes g ,
                   \tag{6}
\]
where \(M_f\) is ordinary multiplication by \(f\) from degree \(j\).
Indeed the edge from \(y\) to \(gy\) changes \(h\) to \(\pi_i\rho(g)h\), undoing the substitution in the polynomial coefficient and leaving just \(\operatorname{Sym}^j\pi_i\rho(g)\) on the input form.
The same calculation works in each rectangular block.

If \(1\le r\le4\), (6), the rank convergence and complex strong Atiyah give the hypothesis of the rank lemma.
For \(X\ne0\) a scalar homogeneous element, the map at \(j=0\) has normalized rank tending to one.
Indeed (6) is then a nonzero column over the group algebra, with positive regular rank at most one, an integer.
Consequently (1) at \(n=m\) gives \(\lim_i\alpha_i\ge1/h_m>0\).
The integer limit can only be one.
For degree zero the same conclusion follows from the group-ring rank convergence itself.
For arbitrary nonzero \(X\), a nonzero minor of its homogeneous top part remains nonzero in \(X_i\), by the highest-degree term of that determinant.
Thus all nonzero elements have asymptotically full normalized rank.
Two of them cannot multiply to zero since \(\operatorname{rank}(AB)\ge\operatorname{rank}A+\operatorname{rank}B-N_i\) for square matrices of size \(N_i\).
This proves the assertion for the group-algebra coefficients and one block of dimension at most four.

### Division coefficients and more than one block

We work with one finite selection of scalars and group elements at a time.
When restricting to a finitely generated subgroup, keep \(D\) in the original ambient affiliated algebra and use its division subring \(D_0\) generated by \(\mathcal A\) and that subgroup.
Here [LL18, Theorem 2.3(3), as recorded in L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) makes \(D\) a division ring, and its matrix ranks coincide with the actual regular ranks by Gaussian elimination in that ring.
Every element of \(D\) has a finite rational expression over \(\mathbb C Q\), since the elements obtained by finite ring operations and inversions of nonzero elements form a division subring.
This justifies the finite selection for any fixed calculation, without a claim about intersections of division closures.

### The rank quotient

For any chosen list \(Z\) of variables put
\[
  \mathcal B(Z):=
      \left(\prod_i M_{N_i}(k_i(Z))\right)
       \Big/\left\{(T_i)_i:\,
                \operatorname{rank}_{k_i(Z)}T_i/N_i\rightarrow0\right\}.
\]
The denominator is a two-sided ideal by the rank inequalities for sums and products.
Adjoining new field variables gives inclusions of these rings since it does not change ordinary matrix ranks.
Use block matrices to represent rectangular matrices over each quotient.
Representatives of any fixed rectangular matrix differ by normalized rank tending to zero, since there are only finitely many blocks.
Multiplication by an invertible matrix over the quotient preserves normalized ranks up to errors tending to zero.
Indeed the direct inequality follows by multiplication of representatives, and the reverse one follows on multiplying back by representatives of the inverse.
A square matrix of fixed block size \(b\) with normalized ranks tending to \(b\) is invertible in the quotient.
At each \(i\) invert the map from a complement of the kernel to its image and extend by zero on a complement of the image.
Both compositions differ from identities by ranks equal to the original rank deficit.
These observations do not assume convergence of ranks for the whole product ring.

The sofic models give an embedding of \(D_0\) into \(\mathcal B(\varnothing)\) that preserves limits of ranks for all fixed rectangular matrices.
To verify this, begin with the homomorphism on the group algebra over \(\mathcal A\), using the word relations off \(o(N_i)\) points and (5).
Suppose the assertion holds for a subring \(R\subset D_0\) and adjoin an inverse of a nonzero \(a\in R\).
Its image is invertible by the preceding rank criterion.
Any rectangular matrix of expressions in \(R\) and this inverse can be written as \(L-U P^{-1}W\), with all four blocks over \(R\) and \(P\) invertible in both settings.
Indeed for each occurrence of a multiplication by \(a^{-1}\) on intermediate columns introduce an unknown \(v\) and the equation \(a v=u\), where \(u\) is the corresponding input.
Evaluate each entry applied to its input coordinate from right to left in each product.
This orders the new equations triangularly with diagonal \(a\), and the outputs are linear in the original and new coordinates.
Elimination on
\[
                       \begin{pmatrix}P&W\\U&L\end{pmatrix}
\]
now computes the desired rank as the rank of the whole matrix minus the size of \(P\), both over \(D_0\) and in the limit.
In particular an expression representing zero maps to zero.
This establishes well-definedness, injectivity and rank convergence after adjoining the inverse.
Finite iteration gives the assertion on all rational expressions.
For any two expressions one uses the common finite sequence of inversions needed by both.

### Adjoining one polynomial block

Suppose that \(T\subset\mathcal B(Z)\) is a division ring generated as a division ring by \(D_0\) and diagonal polynomial variables from blocks already adjoined.
Assume every fixed rectangular matrix over \(T\) has normalized ranks tending to its rank over \(T\).
For \(Z=\varnothing\) take \(T=D_0\).
Let \(W\) be another representation occurring in the common finite-image enlargement with basis \(w_1,\ldots,w_r\), where \(1\le r\le4\), and denote its list of field variables by \(z\).
The diagonal matrices \(Z_i(w_j)\) act by multiplication in the new variables, as above.
Use \(\mathcal B(Z,z)\) for the next quotient.

For \(a\in T\), with representatives \(a_i\) over \(k_i(Z)\), set
\[
             \Phi_j(a):=
                   [\,U_{i,j}(I_{h_j}\otimes a_i)U_{i,j}^{-1}\,]
                    \in M_{h_j}(\mathcal B(Z)),
              \qquad j\ge0.
              \tag{7}
\]
The tensor notation uses a fixed reordering to put the degree spaces at the points of \(Y_i\).
This is a well-defined unital homomorphism by conjugation and the rank bound on errors.
In fact \(\Phi_j(a)\) belongs to \(M_{h_j}(T)\).
On a group element \(g\) it is \(\operatorname{Sym}^j\rho_W(g)\otimes g\) by the edge calculation.
The scalars and the older diagonal variables commute with the basis changes and thus give scalar block matrices.
For inversion, a nonzero \(a\) whose image has entries in \(T\) gives a matrix invertible over \(\mathcal B(Z)\).
It has full rank over \(T\), since otherwise it would have a nontrivial kernel over the embedded division ring.
Hence its inverse has entries in \(T\).
This proves the assertion on the division ring generated by these elements.

Write \(Z(f)\) for the class of the diagonal matrices \(Z_i(f)\).
For a monomial \(w^\beta\) of degree \(j\), one has
\[
            a Z(w^\beta)=
               \sum_{|\gamma|=j} Z(w^\gamma)\Phi_j(a)_{\gamma\beta}.
               \tag{8}
\]
Indeed at an entry \((y,y')\) with image coordinates \(h,h'\), the corresponding block in (7) before passing to the quotient is \((a_i)_{y,y'}\operatorname{Sym}^j(hh'^{-1})\).
Substituting \(h^{-1}\) on the left of its polynomial output gives the substitution \(h'^{-1}\) on the input monomial, exactly the left side of (8).
Thus polynomials with coefficients on the right in \(T\) are closed under multiplication.

Consider a formal homogeneous expression
\[
                   X:=\sum_{|\beta|=m} Z(w^\beta)a_\beta,\qquad a_\beta\in T,
\]
represented by the corresponding polynomial matrices over \(k_i(Z)[z]\).
The multiplication map on input degree \(j\), after the same two changes of basis as in (6), is represented by
\[
                 \sum_{|\beta|=m}
                    (M_{w^\beta}\otimes I)\Phi_j(a_\beta).
                 \tag{9}
\]
Indeed the change of basis at the output takes the diagonal substitution for \(w^\beta\) to ordinary multiplication, leaving the conjugation (7) on coefficients.
The identity in the quotient suffices because the normalized ranks of different representatives differ by a quantity tending to zero at each fixed \(j\).
In particular (9) is a matrix over \(T\), so its normalized ranks have integer limits.
If any \(a_\beta\ne0\), (9) at \(j=0\) is a column of rank one over \(T\).
For \(m>0\) the rank lemma and (1) imply that \(X\) has normalized generic ranks tending to one.
For \(m=0\) this follows directly from the property of \(T\).
The top-degree minor argument extends the conclusion to any nonzero formal polynomial.

Consequently the monomials are right linearly independent over \(T\), and every nonzero element of their polynomial ring \(S_T(W)\) is a unit of \(\mathcal B(Z,z)\).
In particular \(S_T(W)\) is a domain.
The right \(T\)-dimension up to degree \(n\) is \(\binom{n+r}{r}\).
For nonzero polynomials \(x,y\) of degrees at most \(c\), the two right \(T\)-spaces \(x S_T(W)_{\le n}\) and \(y S_T(W)_{\le n}\) have this same dimension and lie in degree at most \(n+c\).
For large \(n\) twice the first dimension exceeds \(\binom{n+c+r}{r}\).
Hence \(x\) and \(y\) have a common nonzero right multiple.
The elements \(a b^{-1}\), \(a,b\in S_T(W)\), \(b\ne0\), therefore form a division subring of \(\mathcal B(Z,z)\).
For addition use common right denominators.
For a product \(a b^{-1}c d^{-1}\) with \(c\ne0\), choose \(b u=c v\ne0\) and write the product as \(a u(dv)^{-1}\).
Inversion of a nonzero fraction exchanges numerator and denominator.

Every fixed rectangular matrix over this next division ring has normalized ranks converging to its division-ring rank.
Indeed Gaussian elimination between invertible matrices in the division ring reduces it to an identity block and zeros, and the same transformations over the quotient preserve the limiting ranks.
This completes the induction.

### Starting with a block of arbitrary finite image

One can first adjoin an arbitrary finite-dimensional representation \(W_0\) of finite image, then use the preceding induction for the other blocks.
Take all the finite-image summands together as \(W_0\).
Write \(K_0:=\ker\rho_{W_0}\) in the selected subgroup, \(H:=Q/K_0\), \(d:=|H|\), and let \(D_1\) be the division subring of \(D_0\) generated by \(\mathcal A\) and \(K_0\).
Choose group representatives \(u_h\) of the cosets.
Then
\[
                 D_0=\bigoplus_{h\in H}D_1u_h
                     =\bigoplus_{h\in H}u_hD_1.
\]
Indeed [LL18, Lemmas 2.7–2.8](../audits/literature/LL18/Yin_U001.md#normal-crossed-product) give independence over the full division closure of \(K_0\), hence over \(D_1\).
The sums agree and are closed under multiplication by conjugation invariance of \(D_1\) and the group cocycle.
They form a division ring, since multiplication on the left by a nonzero element is an injective endomorphism of a finite-dimensional right \(D_1\)-space.
They therefore give \(D_0\).

Let \(D_1[W_0]\) denote the ordinary polynomial ring on the chosen basis of \(W_0\), with variables commuting with \(D_1\).
Use its abstract crossed product by this finite system of representatives, with each \(u_h\) acting on that basis by the matrix of \(h\).
This ring \(S_0\) is a domain by [the polynomial part of C393](Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action).
To reduce to the permutation action there, embed \(W_0\) into copies of the regular representation by \(v\mapsto\sum_{h\in H}e_h\otimes h^{-1}v\), with the second tensor factor carrying the trivial action.
Include these finitely many complex matrix entries in \(\mathcal A\) from the outset.
This induces an injection of the polynomial rings since a basis of the subspace extends to a basis, and the crossed product injection follows coefficient by coefficient.
The cocycle is the actual group cocycle, unchanged in this embedding.
Equivalently the proof of C393 applies over \(D_1\) and \(D_0\) using only the displayed finite decomposition and division.

The models send \(S_0\) into the rank quotient by the same polynomial substitutions and the embedding of \(D_0\).
Indeed elements of \(K_0\) commute there with the diagonal variables of \(W_0\), hence so does \(D_1\), and the representatives have the prescribed action.
For a nonzero \(x\in S_0\) of degree \(c\), there exists \(y\in S_0\) with
\[
                       0\ne xy\in D_1[W_0].
\]
To see this, put \(p_n:=\binom{n+\dim W_0}{\dim W_0}\).
The right \(D_1\)-spaces \(x(S_0)_{\le n}\) and \(D_1[W_0]_{\le n+c}\) have dimensions \(d p_n\) and \(p_{n+c}\), respectively, inside a space of dimension \(d p_{n+c}\).
The sum of these two dimensions exceeds the ambient dimension for large \(n\), since \(p_{n+c}/p_n\rightarrow1\).

Every nonzero polynomial in \(D_1[W_0]\) has normalized ranks tending to one.
For this calculation take representatives for its coefficients that are block diagonal by the image coordinate in \(\pi_i\rho_{W_0}(Q)\).
This is possible for \(K_0\) by the permutation action and for all rational expressions by taking the partial inverses described above separately in each block.
In each block the variables undergo the same invertible linear substitution, so it suffices to compute the generic rank with the ordinary variables.
Choose the leading monomial in a fixed monomial order before substitution.
In each block select a nonzero minor of the corresponding coefficient matrix of size equal to its rank, with the size zero allowed.
In the polynomial minor its highest possible monomial has coefficient equal to this nonzero determinant.
The sum of these sizes is the rank of the whole leading coefficient matrix, whose normalized rank tends to one since its class is nonzero in \(D_1\).
This proves the assertion for \(xy\), and the product rank inequality gives the same conclusion for \(x\).
Thus \(S_0\) embeds with all nonzero elements invertible in the quotient.
Its fraction division ring and the required matrix ranks follow by the preceding dimension and elimination arguments, since the monomials are a right \(D_0\)-basis by the crossed product decomposition.

### Tensor products and nonsplit filtrations

For a direct sum of the blocks, this construction contains the subring of all polynomials with coefficients on the right in \(D_0\).
The variables from different blocks are diagonal and commute.
Equations (7) and (8) for the joint representation show closure with coefficients in \(D_0\), since on \(D_0\) the matrices in (7) use only those coefficients.
The joint monomials are right linearly independent over \(D_0\) by the successive independence over each larger coefficient division ring.
Consequently every nonzero polynomial in this subring has normalized ranks tending to one.
It has its own division ring of fractions by the same dimension argument with all variables together.

Let \(U\) embed into a finite direct sum of tensor products of representations of dimension at most four or of finite image.
There is a \(Q\)-equivariant injection of polynomial algebras \(\operatorname{Sym}U\rightarrow\operatorname{Sym}W\), where \(W\) is a direct sum of copies of the individual factors.
Indeed first use the linear inclusion on \(U\).
For a tensor summand \(T_1\otimes\cdots\otimes T_l\) of dimension \(e\), use \(e\) separate copies of the list \(T_1,\ldots,T_l\), disjoint for different summands.
Send a simple tensor \(v_1\otimes\cdots\otimes v_l\) to \(\sum_{a=1}^e v_1^{(a)}\cdots v_l^{(a)}\), where superscripts denote copies.
The rule is multilinear and equivariant.
On dual points the resulting polynomial map sums \(e\) simple tensors of covectors.
It is surjective since expansion in a tensor product basis uses at most \(e\) terms, with scalar factors absorbed into the first covector.
This proves injectivity on polynomials over \(\mathbb C\).
Zero summands may be omitted and a trivial factor can be used for a trivial representation.

Include \(U,W\), their actions and the coefficients of the polynomial substitution in the common data.
For any nonzero formal polynomial in \(U\) with coefficients on the right in \(D_0\), its substitution in \(W\) is nonzero.
Indeed the scalar substitution is injective over the fraction field of \(\mathcal A\) by its injectivity over \(\mathbb C\), and the former field is central in \(D_0\).
Expanding the finitely many coefficients in a basis over that field gives the assertion.
The finite models of the substituted polynomial are obtained by that substitution in the models for \(U\), since the substitution commutes with the image action at each point.
Nonzero minors after substitution come from nonzero minors before substitution.
Thus full normalized generic rank passes to \(U\).
This argument requires no injectivity assertion for the substitutions after reduction.

Now choose a basis adapted to a \(Q\)-invariant filtration of \(V\) as in the statement, omitting zero quotients.
Give basis vectors in level \(j\) weight \(j\), starting with one.
Every \(\rho(g)\) and its inverse send a basis vector to a linear combination of vectors of no larger weight, and the terms of equal weight realize the associated graded action.
Include the original representation in the enlargement \(H_i\), and project to its actions on the graded pieces for the preceding construction.
These projections are well defined because all matrices preserve the given flag after reduction in this basis.
All the constructions then use the same \(Y_i\) and the same models of \(D_0\).

For a nonzero formal polynomial with coefficients on the right in \(D_0\), the model obtained by using the original representation has highest prescribed weight part equal to the graded model of the formal highest-weight part.
Indeed each diagonal substitution by \(h^{-1}\) has this property, and the coefficients from \(D_0\) have weight zero.
The graded model has normalized rank tending to one by the result for \(U\), applied to the direct sum of the successive quotients.
Every nonzero minor of that part survives by considering the highest weight of its determinant.
Thus the models for the original representation have normalized rank tending to one as well.
Equations (7) and (8) on \(D_0\) are valid for the original representation in every dimension and give the multiplication with polynomial coefficients on the right.
The independence, domain, fraction and matrix rank conclusions follow as before.

Finally, on \(D_0\) the maps (7) for any representation used here are the unique extensions of the twists on group elements, since they are forced on rational expressions by the unital ring operations and inversion.
In particular they agree on all common finite selections of inputs.
This is compatible with [BJZ24, Theorem 1.1, pp. 1–2](../literature/pdf/BJZ24--arxiv-v2.pdf#page=1), which asserts the rank scaling for twists of group-ring matrices of sofic groups.
Taking the union over finite selections defines the same polynomial product on all of \(D\).
In particular associativity follows on each finite calculation from the product in the rank quotient and the independence of the monomials.
A change of basis on \(V\) conjugates each twist by the scalar change of basis on the symmetric power.
By uniqueness the same holds after extending to \(D\), so the multiplication is independent of basis.
Any proposed relation, product or matrix calculation involves only finitely many such expressions.
The dimension argument for right fractions applies directly over \(D\) as well.
The zero-dimensional representation gives just \(D\).

### Source and verification scope

The search of 13 December 2026 concerned polynomial rings over division rings with a matrix twisting the variables, noncommutative symmetric algebras and Hilbert series.
The local finite-action argument did not supply the infinite-image case, and the preliminary searches on skew PBW and multivariate Ore extensions did not provide the required general domain statement.
The subsequent search for positive decompositions of Betti tables of non-Cohen–Macaulay modules located [BS12, arXiv:0803.1645v1](https://arxiv.org/abs/0803.1645v1).
The title, introduction and the indicated definitions, statement and proof interface on pp. 2–3 and 10–11 were inspected, including the reduction to Eisenbud–Schreyer's inequalities.
The argument invokes the decomposition theorem as an external result, without an audit of those inequalities or a claim of uniqueness outside a chosen chain.
For [BJZ24, arXiv:2201.03268v2](https://arxiv.org/abs/2201.03268v2), pp. 1–6 were consulted for the twisted rank statement, finite-image construction, change of basis and algebraic-coefficient rank comparison.
The direct comparison (5) covers the finitely generated complex coefficient rings in this argument.
The cited inputs are used at these scopes only.

## Assessment history

### Decision twisted-polynomials

| Field | Value |
| --- | --- |
| date | 2026-12-13T03:06 |
| status | open |
| reason | The Hilbert function bound, finite models, extension of twists and domain assertion with their full scope await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both results, arbitrary characteristic in the ordinary rank lemma, the precise representation condition, division coefficients, right fractions and fixed matrix rank limits. |
| argument | [Proof](#argument) | Whole argument including (1)–(9), the four-variable estimate and its limitation, the finite-index block, tensor substitutions and arbitrary finite selections. |
| dependency | [Pure Betti diagrams](../literature/pdf/BS12--arxiv-v1.pdf#page=10) | Boij and Söderberg, arXiv v1, §2, pp. 2–3 and Theorem 2, pp. 10–11, positive decomposition and the Hilbert series and pure table formulas over fields of arbitrary characteristic. |
| dependency | [Sofic approximation](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Regular rank convergence for fixed matrices of the chosen finitely generated subgroup, over complex coefficients. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18, Theorem 2.3(3), for the torsion-free integer rank hypothesis and actual division closure. |
| dependency | [Finite-index decomposition](../audits/literature/LL18/Yin_U001.md#normal-crossed-product) | Lemmas 2.7–2.8 for independence over the division closure of a normal subgroup of finite index. |
| dependency | [Finite action](Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Polynomial part over the actual crossed division ring, applied after embedding the finite-image block into permutations. |
| support | [Twisted ranks](../literature/pdf/BJZ24--arxiv-v2.pdf#page=4) | Boschheidgen and Jaikin-Zapirain, arXiv v2, Theorem 1.1 and the construction of Lemma 3.2 and Claims 3.3–3.5. The specialization and extension arguments used here are provided directly. |

### Decision reviewed-twisted-polynomials

| Field | Value |
| --- | --- |
| date | 2026-12-13T03:21 |
| status | proved |
| reason | The independent review checks the integer rank lemma, its range, the compatible finite models, all coefficient extensions and the full representation hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both results, arbitrary characteristic in the ordinary rank lemma, the precise representation condition, division coefficients, right fractions and fixed matrix rank limits. |
| argument | [Proof](#argument) | Whole argument including (1)–(9), the four-variable estimate and its limitation, the finite-index block, tensor substitutions and arbitrary finite selections. |
| dependency | [Pure Betti diagrams](../literature/pdf/BS12--arxiv-v1.pdf#page=10) | Boij and Söderberg, arXiv v1, §2, pp. 2–3 and Theorem 2, pp. 10–11, positive decomposition and the Hilbert series and pure table formulas over fields of arbitrary characteristic. |
| dependency | [Sofic approximation](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Regular rank convergence for fixed matrices of the chosen finitely generated subgroup, over complex coefficients. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18, Theorem 2.3(3), for the torsion-free integer rank hypothesis and actual division closure. |
| dependency | [Finite-index decomposition](../audits/literature/LL18/Yin_U001.md#normal-crossed-product) | Lemmas 2.7–2.8 for independence over the division closure of a normal subgroup of finite index. |
| dependency | [Finite action](Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Polynomial part over the actual crossed division ring, applied after embedding the finite-image block into permutations. |
| support | [Twisted ranks](../literature/pdf/BJZ24--arxiv-v2.pdf#page=4) | Boschheidgen and Jaikin-Zapirain, arXiv v2, Theorem 1.1 and the construction of Lemma 3.2 and Claims 3.3–3.5. The specialization and extension arguments used here are provided directly. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0368_v1.md#twisted-polynomials) | Both statements, all steps of the proof and the external and internal interfaces used. |

## Current assessment

[Selected decision](#decision-reviewed-twisted-polynomials)
