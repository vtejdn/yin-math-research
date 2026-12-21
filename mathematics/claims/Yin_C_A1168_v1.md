---
author: Yin
---
# Central Fourier ranks, invariant subspaces of the shift and ordered projections

Let a matrix over a group ring act by left convolution.
After Fourier transformation on an infinite cyclic central subgroup, what forces the rank to have the same value at almost every character?
A bounded section cocycle gives a uniform bound on the degrees of the right translations.
The bound survives passage to the closure of the range if one first chooses the coordinates using the unilateral shift.
When the cocycle takes only the values zero and one, the resulting representations carry a linearly ordered family of projections.
We give conditions on this family that imply constancy of the rank and identify a difficulty on its diffuse part.

This investigation for Yin on 21 December 2026 UTC concerns the [central quotients](../strategies/Yin_S_A0048.md#the-central-quotients) in the [torsion-free](../tasks/Yin_T_A0001_v1.md#contract) and [finitely presented](../tasks/Yin_T_A0004_v2.md#contract) rank questions.
The main researcher suggested passing to the invariant subspace of the shift.
A delegated researcher developed the comparisons and their limits here.
For torsion-free hyperbolic quotients the relevance of constancy is particularly direct.
Under the [finite polynomial conclusion of C1166, part 3](Yin_C_A1166_v1.md#statement), an almost everywhere constant rank is integral.
Our comparison uses the separate traces at the characters.
See [C761](Yin_C_A0761_v1.md#two-different-central-characters) and [C777](Yin_C_A0777_v1.md#setting-and-conclusions) for obstructions to using a common trace.

## Statement

### Regular dimension and Hardy spaces

Take a countable group \(G\) and a bounded normalized integral two-cocycle \(a\) for the trivial action.
Thus \(a(e,g)=a(g,e)=0\) and
\[
 a(g,h)+a(gh,k)=a(g,hk)+a(h,k).
\]
For \(z\) in the circle \(\mathbb T\) write
\[
 L_g(z)\delta_h=z^{a(g,h)}\delta_{gh}
 \qquad\text{on }\ell^2(G).
\]
These unitaries have multiplier \(z^{a(g,h)}\).
Use \(L_g^{(j)}\) for \(j\) copies.

**Definition.**
For a system of unitaries \(U_g(z)\) on a Hilbert space \(K\) with the same multiplier, suppose there is an isometry \(J:K\rightarrow\ell^2(G)^j\) intertwining the two systems.
Its von Neumann dimension in this representation is
\[
 d_U(z)=\sum_{i=1}^j\|J^*\delta_{i,e}\|^2,                         \tag{1}
\]
where \(\delta_{i,e}\) denotes the identity vector in the \(i\)-th summand.
We only need finite \(j\).
The formula is independent of the embedding, as shown below.
It sums the identity diagonal of the image projection without dividing by \(j\).

We use Haar probability measure and put \(H^2(D)\subset L^2(\mathbb T,D)\) equal to the subspace with no negative Fourier coefficients for a separable Hilbert space \(D\).
An inner multiplier from \(K\) to \(D\) here is a measurable operator field \(\Theta(z)\) that is isometric almost everywhere and takes \(H^2(K)\) into \(H^2(D)\) by multiplication.
An outer multiplier into \(K\) has dense range on the corresponding Hardy spaces.
These are the conventions of [Dritschel and Rovnyak, §4, p. 12](../literature/pdf/DR10--author-survey.pdf#page=12) with the source of the inner factor restricted to its isometric subspace and the target of the outer factor restricted accordingly.

### The polynomial representations

Let \(X(z):\ell^2(G)^n\rightarrow\ell^2(G)^m\) be a Laurent polynomial in \(z\) with bounded operator coefficients satisfying
\[
                 X(z)L_g^{(n)}(z)=L_g^{(m)}(z)X(z)
\]
for every \(g,z\).
Let \(r(z)\) be the dimension (1) of \(\overline{\operatorname{ran}X(z)}\) with the restricted action.
This includes the central Fourier matrices above, with \(G\) the opposite group of the quotient.
Choose \(b\in\mathbb Z\) and \(l\ge0\) so that \(B(z)=z^bX(z)\) has exponents in \([0,l]\).

1. There are a fixed separable \(K\), an inner \(\Theta:K\rightarrow\ell^2(G)^m\) and an outer operator polynomial \(Y:\ell^2(G)^n\rightarrow K\) of degree at most \(l\) with
   \[
        B(z)=\Theta(z)Y(z),\qquad
        \Theta(z)K=\overline{\operatorname{ran}X(z)}
        \quad\text{almost everywhere}.
   \]
   There are Laurent polynomials \(U_g\) with
   \[
   \begin{aligned}
        U_g(z)&=\Theta(z)^*L_g^{(m)}(z)\Theta(z)
                   \quad\text{almost everywhere},\\
        \min_h a(g,h)&\le j\le \max_h a(g,h)
                \quad\text{for each exponent }j\text{ of }U_g .
   \end{aligned}                                                    \tag{2}
   \]
   At **every** \(z\in\mathbb T\) these are unitaries with multiplier \(z^{a(g,h)}\) and \(Y L_g^{(n)}=U_gY\).
   Almost everywhere \(r(z)=d_U(z)\).
   If \(X(z)\ge0\) and its exponents lie in \([-b,b]\) with \(b\ge0\), take \(l=2b\).
   Then \(z^{-b}Y\Theta\) agrees almost everywhere with a positive Laurent polynomial on \(K\) with exponents in \([-b,b]\) and with zero kernel almost everywhere.

2. Suppose \(a\) takes values in \(\{0,1\}\).
   Then with \(V_g=U_g(1)\),
   \[
       U_g(z)=V_g(I-P_g+zP_g),\qquad
       V_h^*P_g V_h+P_h=P_{gh}+a(g,h)I.                             \tag{3}
   \]
   The \(P_g\) are orthogonal projections linearly ordered by inclusion of their ranges.
   For \(K\ne0\) their simultaneous spectral coordinates give a compact metrizable ordered space \(\Omega\), with a projection-valued measure \(E\) on \(K\), a probability measure \(\mu\) with the same null sets, continuous coordinates \(p_g:\Omega\rightarrow\{0,1\}\) and an action of \(G\) by homeomorphisms.
   Writing \(M_f=\int f\,dE\), one has
   \[
   \begin{aligned}
       P_g &= M_{p_g},\qquad V_g E(A)V_g^*=E(gA),\\
       p_g(x)-p_g(y)&=\mathbf1_{x>y}-\mathbf1_{gx>gy}.
   \end{aligned}                                                    \tag{4}
   \]
   The action preserves the measure class of \(\mu\).

### A kernel test

3. In part 2 fix \(s,t\in\mathbb T\) for which both systems admit the embeddings in (1), and put \(q=t/s\).
   Suppose there are bounded Borel maps \(f,h:\Omega\rightarrow\ell^2(\mathbb N)\) such that
   \[
   \begin{aligned}
     k(x,y)&=\sum_j f_j(x)\overline{h_j(y)},\qquad
                k(x,x)=1\quad(\mu\text{-almost everywhere}),\\
     k(gx,gy)&=q^{p_g(x)-p_g(y)}k(x,y)
                \quad(\mu\times\mu\text{-almost everywhere for each }g).
   \end{aligned}                                                    \tag{5}
   \]
   Then \(d_U(s)=d_U(t)\).
   In particular \(r\) is almost everywhere constant if a conull invariant Borel subset of \(\Omega\) admits a countable Borel partition permuted by \(G\) such that the stabilizer of each piece preserves a Borel probability measure on \(\Omega\).
   The measure can depend on the piece and can be singular.
   This includes a single invariant probability on \(\Omega\), a purely atomic spectral measure, and a partition into translates of a Borel set with trivial stabilizer.

4. The formula \(q^{-\mathbf1_{x>y}}\) always satisfies the diagonal and transformation identities in (5).
   If \(\mu\) has no atoms and \(q\ne1\), this kernel has no bounded Hilbert space factorization of the indicated form, even up to product null sets.
   If also the diagonal action on \((\Omega^2,\mu\times\mu)\) is ergodic, no kernel satisfies all of (5).
   Here ergodicity means that every measurable set invariant modulo null sets has measure zero or one.

### Uniform approximation and multiplicity

5. A uniform estimate on individual group elements alone cannot compare the dimensions.
   For the ordinary left regular representation \(\lambda\) of the free group \(F_2\), for all positive integers \(j,k\) and every \(\varepsilon>0\), there exists a unitary
   \(W:\ell^2(F_2)^j\rightarrow\ell^2(F_2)^k\) with
   \[
        \sup_{g\in F_2}\|W\lambda_g^{(j)}-\lambda_g^{(k)}W\|
               <\varepsilon .                                     \tag{6}
   \]
   The dimensions are \(j\) and \(k\).
   For comparison, any family of **ordinary** unitary representations on a fixed separable space whose operators are Laurent polynomials of uniformly bounded degree on both sides is unitarily equivalent to a fixed representation almost everywhere.
   In particular the ranks in part 1 are almost everywhere constant when \(a\) is the coboundary of a bounded integer-valued function.
   Thus the pairs in (6) exhibit the loss in keeping only a uniform norm estimate.

## Argument

### Frame identity and the central Fourier convention

Use inner products linear in the first variable.
If \(J\) is as in (1), put \(\xi_i=J^*\delta_{i,e}\).
Since the unitaries intertwine and preserve the image and its orthogonal complement, \(U_g(z)\xi_i=J^*\delta_{i,g}\).
In particular these vectors form a Parseval frame, in the sense that
\[
          \sum_{g,i}|\langle v,U_g(z)\xi_i\rangle|^2=\|v\|^2
                      \qquad(v\in K).                               \tag{7}
\]
For a second such family \(\eta_j\), sum \(|\langle U_g(z)\xi_i,\eta_j\rangle|^2\) in the two orders.
The sum equals both \(\sum_j\|\eta_j\|^2\) and \(\sum_i\|\xi_i\|^2\), since \(U_g(z)^*\) is a unit scalar times \(U_{g^{-1}}(z)\).
This proves the assertion about (1).

In a central extension \(H\) of \(Q\) by \(\langle w\rangle\simeq\mathbb Z\), take a normalized section \(u\) with \(u(x)u(y)=w^{c(x,y)}u(xy)\) and bounded \(c\).
Send \(\delta_{w^j u(x)}\) to \(z^j\delta_x\).
This identifies the regular Hilbert space unitarily with \(L^2(\mathbb T,\ell^2(Q))\).
Left multiplication by \(w^i u(y)\) acts by \(\delta_x\mapsto z^{i+c(y,x)}\delta_{yx}\).
It is a Laurent polynomial with bounded operator coefficients, by splitting the basis according to the finitely many values of \(c(y,x)\).
Right multiplication by \(u(g)\) gives \(L_g(z)\) for \(G=Q^{\mathrm{op}}\) and \(a(g,h)=c(h,g)\).
These two actions commute, so every finite matrix over \(\mathbb C H\) has the required form.

The projection onto the closure of the range is the strong limit of
\[
                 XX^*(XX^*+\epsilon I)^{-1}
                  \quad\text{as }\epsilon\downarrow0.
\]
At each positive \(\epsilon\) the field is norm continuous and the formula also gives the operator on the full \(L^2\) space by pointwise multiplication.
The fields are contractions, so taking the limit gives the fiber projections on the full space by dominated convergence.
This proves measurability and shows that the group rank is \(\int r(z)\,dz\) by testing the identity vectors.
For the convention using the codimension of the kernel, the polar partial isometry intertwines the input and output actions on the respective supports.
Apply (1) and (7) to those two embeddings of the initial space to see equality of the two rank conventions.

### The invariant subspace of the shift

We give the shift argument to keep track of the degrees after changing coordinates.
For the standard inner-outer factorization and the degree of the outer polynomial see [Dritschel and Rovnyak, pp. 4–6](../literature/pdf/DR10--author-survey.pdf#page=4), especially Lemma 2.4, and [p. 12](../literature/pdf/DR10--author-survey.pdf#page=12).
Here one can extend a rectangular multiplier by zero on a direct sum and then use the actual initial and final spaces.
We verify the required instances directly.

Let \(D=\ell^2(G)^m\), let \(S\) denote multiplication by \(z\), and set
\[
      \mathcal M=\overline{B H^2(\ell^2(G)^n)}\subset H^2(D),
      \qquad K=\mathcal M\ominus S\mathcal M .
\]
This construction of \(K\) works for any closed \(S\)-invariant subspace.
The \(S^jK\) for \(j\ge0\) are mutually orthogonal and span \(\mathcal M\) after closure.
Indeed the remaining part lies in every \(S^jH^2(D)\), whose intersection is zero.

View a countable orthonormal basis \(u_i\) of \(K\) as measurable \(D\)-valued functions.
The Fourier coefficients of \(\langle u_i(z),u_j(z)\rangle\) are determined by the inner products of their nonnegative shifts.
By uniqueness of Fourier coefficients in \(L^1\), this function equals \(\delta_{ij}\) almost everywhere.
Thus \(u_i\mapsto u_i(z)\) extends off one null set to an isometry \(\Theta(z)\), measurable on each vector by countable approximation.
Define the field arbitrarily as zero on the exceptional set.
Multiplication by it is an isometry from \(H^2(K)\) onto \(\mathcal M\), first on polynomials and then by completion.
Adjoints are measurable on each vector by the same basis expansion.

Put \(Y(z)=\Theta(z)^*B(z)\).
Multiplication by \(Y\) on the input Hardy space is multiplication by \(B\) followed by the inverse of the isometry onto \(\mathcal M\).
Hence it has dense range in \(H^2(K)\).
Testing \(B=\Theta Y\) on constant vectors in a countable dense set gives the field equality almost everywhere.
The columns of \(Y\) on constant vectors have no negative Fourier coefficients.
The coefficient of degree \(j>l\) against \(u_i\) vanishes by orthogonality of \(Bv\) to \(S^j u_i\) for constant \(v\).
The remaining coefficients are bounded operators by the uniform essential norm bound.
We use this polynomial representative of \(Y\) everywhere.
For a countable dense list of constant \(K\)-valued functions, approximate each in \(H^2(K)\) by values of the multiplier \(Y\) and pass to a subsequence converging almost everywhere for each approximation.
At almost every \(z\) the range of \(Y(z)\) is therefore dense in \(K\), giving the asserted range of \(\Theta(z)\).

Let \(\alpha_g=\min_h a(g,h)\) and \(\beta_g=\max_h a(g,h)\).
Both \(z^{-\alpha_g} L_g^{(m)}\) and \(z^{\beta_g} L_g^{(m)*}\) preserve \(\mathcal M\).
In fact they are analytic polynomials and pass through \(B\) to the corresponding input multipliers by the intertwining identity and unitarity.
Transporting them by \(\Theta\) gives multipliers preserving \(H^2(K)\).
For \(U_g=\Theta^* L_g^{(m)}\Theta\), the two conditions say that \(z^{-\alpha_g}U_g\) and \(z^{\beta_g}U_g^*\) have only nonnegative Fourier coefficients.
This proves (2), again using separability to choose representatives.
The range of \(\Theta(z)\) reduces all \(L_g^{(m)}(z)\) almost everywhere.
This gives unitarity, the product law and \(Y L_g^{(n)}=U_gY\) almost everywhere, hence everywhere by continuity of the polynomial representatives.
Here and below the countability of \(G\) allows one common conull set for all group equations.
Equation (1) applied to \(\Theta(z)\) gives \(r(z)=d_U(z)\) there.

For positive \(X\) we have
\[
                  z^{-b}Y\Theta=\Theta^* X\Theta
\]
almost everywhere.
The right side is positive and has zero kernel there since the closure of the range of a self-adjoint operator is the orthogonal complement of its kernel and \(\Theta\) is isometric onto that complement.
The left side has no exponents below \(-b\).
Taking adjoints gives the other bound, and continuity of the resulting Laurent polynomial gives positivity at every point.

### From degree one to an ordered space

When \(a\) takes values in \(\{0,1\}\), write \(U_g=A+zB_1\) for a fixed \(g\).
Unitarity gives \(A^*B_1=AB_1^*=0\) and \(A^*A+B_1^*B_1=I\).
It follows that \(B_1^*B_1\) is a projection since \((A^*A)(B_1^*B_1)=0\).
With \(P_g=B_1^*B_1\) and \(V_g=A+B_1\) this gives the first identity in (3).
At \(z=1\) the multiplier is trivial.
Differentiating \(U_g U_h=z^{a(g,h)}U_{gh}\) at \(1\) and multiplying by \(V_{gh}^*\) on the left gives the other identity in (3).
If \(a(g,h)=0\) it gives \(P_h\le P_{gh}\).
If \(a(g,h)=1\) it gives \(P_{gh}\le P_h\).
Every pair occurs in this way, so the projections commute.

We describe the measure space explicitly when \(K\ne0\).
In \(\{0,1\}^G\) assign to each cylinder specifying finitely many bits the product of the corresponding \(P_g\) or \(I-P_g\).
Let \(\Omega\) be the complement of the union of the cylinders whose product is zero.
It is compact and metrizable, and the coordinate functions \(p_g(x)=x_g\) separate its points.
All coordinate orders imposed by \(P_g\le P_h\) hold pointwise on \(\Omega\).
Thus the coordinatewise partial order is total there.
Indeed two opposite strict comparisons at different coordinates would contradict one of the two orders on the associated projections.
The strict comparison relation is Borel, being the union of the sets of strict comparison at individual coordinates.

For clarity, the cylinder prescription gives a countably additive projection-valued measure as follows.
On finite unions of cylinders, refinement gives a finitely additive projection prescription \(E_0\) with multiplication corresponding to intersections.
Each vector \(v\) gives a finite positive premeasure \(\|E_0(\cdot)v\|^2\), since a clopen set covered by disjoint clopen sets has a finite subcover.
Extend to the generated Borel sets by the measure extension theorem.
Let \(\mu\) be a weighted average of the resulting measures for an orthonormal basis, with strictly positive weights summing to one.
The complement of \(\Omega\) has measure zero, since there are countably many cylinders.
Each Borel set can be approximated in \(\mu\)-measure by finite unions of cylinders.
For instance the class admitting such approximation is closed under complements and countable unions by finiteness of the measure.
On each basis vector the squared norm of the difference of two approximating projections is the corresponding basis measure of the symmetric difference.
Hence the projections converge strongly, independently of the approximation, by uniform boundedness and density.
The limits \(E(A)\) satisfy the multiplication and complement rules by strong convergence on bounded sets.
Their diagonal values in the basis are the extended basis measures, giving countable additivity on orthogonal unions and precisely the null sets of \(\mu\).
This gives \(P_g=M_{p_g}\) and the bounded measurable functional calculus by uniform approximation with simple functions.

By (3),
\[
                  p_h(gx)=p_{hg}(x)+a(h,g)-p_g(x).                 \tag{8}
\]
Indeed the right side is the function for \(V_g^*P_h V_g\).
Every finite bit pattern occurring in (8) at a point of \(\Omega\) is attained on a nonempty clopen neighborhood whose projection is nonzero.
The corresponding conjugated projections show that all values are bits and the pattern is allowed in \(\Omega\).
Thus (8) defines a continuous map into \(\Omega\).
Composition of the conjugations and separation by coordinates give the group action, including continuous inverses.
The conjugation formula extends from cylinders to Borel sets by countable additivity, giving covariance and preservation of the measure class.
When \(x>y\), \(p_g(x)-p_g(y)\) is zero or one.
In the first case (8) preserves their order, and in the second it reverses their order, using injectivity to exclude equality.
This proves (4) also for \(x<y\) by exchange and for equal points directly.

### Comparing the two dimensions

Take families \(\xi_i\) for \(U(s)\) and \(\eta_j\) for \(U(t)\) obtained as in (7).
For each \(g,i,j\), form the complex measure
\[
           \alpha_{gij}(A)=\langle U_g(s) E(A)\xi_i,\eta_j\rangle.
\]
It is absolutely continuous with respect to \(\mu\), and its variation is at most \(\|\xi_i\|\|\eta_j\|\) by orthogonality on disjoint sets and Cauchy–Schwarz.
Write \(\gamma_{gij}=\alpha_{gij}\times\overline{\alpha_{gij}}\).
For each such product measure integrate the two sides of the transformation rule in (5).
We will sum the resulting numbers.
The order of these operations matters.

On the left, the contribution of the coordinate \(\nu\) of the factorization to the integral is
\[
 \langle U_g(s)\xi_i,M_{\overline{f_\nu}}\eta_j\rangle
 \ \overline{\langle U_g(s)\xi_i,M_{\overline{h_\nu}}\eta_j\rangle}.
                                                                    \tag{9}
\]
Here we used \(U_g(s)M_{\varphi\circ g}=M_\varphi U_g(s)\) for bounded Borel scalar functions \(\varphi\), by covariance and (3).
The series of integrands can be integrated termwise against each \(\gamma_{gij}\) by the uniform bound on the sum of absolute values from Cauchy–Schwarz.
Moreover the first factors of (9) have sum of squares over all four indices equal to
\(\sum_{\nu,j}\|M_{\overline{f_\nu}}\eta_j\|^2\le\|f\|_\infty^2 d_U(t)\) by (7), with the analogous bound for \(h\).
This gives absolute summability of the products.
Summing first over \(g,i\) by polarization of (7) and then over \(\nu,j\) therefore gives
\[
             \sum_j\int k(x,x)\,d\|E(x)\eta_j\|^2=d_U(t),
\]
where the scalar measure in this integral takes \(A\) to \(\|E(A)\eta_j\|^2\).

On the right use \(U_g(t)=U_g(s)M_{q^{p_g}}\).
The corresponding products are
\[
 \langle U_g(t)M_{f_\nu}\xi_i,\eta_j\rangle
 \ \overline{\langle U_g(t)M_{h_\nu}\xi_i,\eta_j\rangle}.
\]
The same argument now sums over \(g,j\) using (7) for the adjoint unitaries at \(t\), and gives \(d_U(s)\).
This proves the test.

For its partition consequence, take one piece \(A\) in each orbit of pieces and a probability \(\nu_A\) on \(\Omega\) invariant under its stabilizer.
Set \(\nu_{gA}=g_*\nu_A\), well defined by invariance.
Use the Hilbert space direct sum of the spaces \(L^2(\Omega,\nu_A)\) over **all** pieces.
They are separable since the countable cylinder algebra gives dense simple functions in each.
For \(x\in A\) take the same vector for \(f(x)\) and \(h(x)\), supported in that summand and given there by
\[
                          u\longmapsto q^{-\mathbf1_{x>u}}.
\]
These are measurable unit vectors.
Indeed the comparison is Borel, so inner products with the countable basis are measurable by integration, and finite basis approximations converge pointwise in norm.
Embed the direct sum in \(\ell^2(\mathbb N)\) and extend both maps by zero outside the conull set.
Different pieces give zero inner product before and after the action.
Within one piece, use the change of variable \(u\mapsto gu\) and (4) twice.
The terms involving \(p_g(u)\) cancel, yielding exactly (5).
In the atomic case the positive mass points form a countable invariant set and each point stabilizer preserves the point mass.
If an orbit of disjoint pieces has a stabilizer fixing a point outside the chosen piece, its point mass works just as well.

### The obstruction on a diffuse ordered space

Identity (4) verifies both scalar identities for \(k_0(x,y)=q^{-\mathbf1_{x>y}}\).
Suppose \(\mu\) has no atoms.
Embed \(\Omega\) in the real line by \(x\mapsto v(x)=\sum_{j\ge1}3^{-j} p_{g_j}(x)\), where the \(g_j\) enumerate \(G\).
A finite \(G\) would give a finite \(\Omega\), already excluded.
The map is continuous and strictly increasing by the coordinate order.
The distribution function \(F\) of \(v\) is continuous by absence of atoms, so \(u(x)=F(v(x))\) is uniform on \([0,1]\).
Indeed for \(0<c<1\) the largest \(b\) with \(F(b)=c\) exists and \(\mu\{u\le c\}=F(b)\).
The two orders agree for product-almost every pair, because two independent values of \(u\) coincide with probability zero.

Consider the integral operator with kernel \(k_0\) on \(L^2(\Omega,\mu)\), acting by integrating against the second variable.
On functions of \(u\) it is the sum of the constant kernel and \(q^{-1}-1\) times the Volterra operator \(v_0\mapsto\int_0^u v_0(s)\,ds\).
On the orthonormal sequence \(e_n(x)=\exp(2\pi i n u(x))\), \(n\ge1\), its diagonal entries are
\[
                            \frac{q^{-1}-1}{2\pi i n}.              \tag{10}
\]
A kernel \(\sum_j f_j(x)\overline{h_j(y)}\) as in (5) gives an absolutely summable diagonal on any orthonormal sequence.
Indeed the sum of the absolute values is at most
\[
        \left(\sum_j\|f_j\|_2^2\right)^{1/2}
        \left(\sum_j\|h_j\|_2^2\right)^{1/2}
\]
by Bessel's inequality and Cauchy–Schwarz.
Thus even the rank-one constant kernel, upon multiplication by \(k_0\), loses the trace-class estimate needed for this summation when \(q\ne1\).

If the pair action is ergodic, the quotient \(k/k_0\) would be essentially constant, since its real and imaginary parts have invariant level sets modulo null sets.
By (10) the constant would have to be zero.
A factorization as in (5) cannot vanish product-almost everywhere and have diagonal one.
Indeed push \(\mu\) forward by \(x\mapsto(f(x),h(x))\) into the product of two separable Hilbert spaces.
The support of this probability has full measure by the countable base.
The function \(((v,w),(v',w'))\mapsto\langle v,w'\rangle\) is continuous, so vanishing almost everywhere for the product probability forces vanishing on the square of the support.
In particular its diagonal vanishes, a contradiction.
This excludes the indicated comparison under those hypotheses.
It leaves open whether the dimensions themselves differ and whether the hypotheses occur for a given group ring matrix.

### Why uniform norm estimates lose multiplicity

The degree bound in (2) implies \(\sup_g\|U_g(s)-U_g(t)\|\le C|s-t|\), with \(C\) depending only on the exponent bound.
Indeed every Fourier coefficient has norm at most one by unitarity.
We first show a stronger consequence of the polynomial hypothesis for **ordinary** representations and then establish (6).
For context [Burger, Ozawa and Thom, Theorem 4.6, p. 123](../literature/pdf/BOT13.pdf#page=15) deform the regular representation of the free group of countable rank to irreducible representations in the uniform topology.
Our comparison concerns two specified finite regular multiplicities on \(F_2\).

Let \(T_g(z)\) be ordinary unitary representations on \(D\) with exponents in \([-d,d]\).
In \(H^2(D)\) take the closed span of all \(z^d T_g H^2(D)\).
This is shift invariant, contains \(z^d H^2(D)\) by the identity element and is carried onto itself by every \(T_h\) under multiplication on \(L^2(\mathbb T,D)\).
The wandering space in the shift argument is carried onto itself as well, since these multipliers commute with the shift.
It thus carries a fixed representation.
The inner field from that argument is onto \(D\) almost everywhere by the inclusion of \(z^d H^2(D)\), testing constant vectors shifted by \(d\).
It intertwines the fixed representation with \(T_g(z)\) almost everywhere by testing a countable basis of the wandering space.
This proves the assertion for ordinary representations.
The same reasoning applies after removing a multiplier \(z^{a(g,h)}\) if \(a(g,h)=b(g)+b(h)-b(gh)\) with a bounded integer-valued \(b\).
Multiply each operator by \(z^{-b(g)}\).
For \(L_g\) the resulting ordinary representation is conjugate to \(\lambda_g\) by \(\delta_h\mapsto z^{-b(h)}\delta_h\), so the dimension is unchanged.

To prove (6), start with \(F_N\) for \(N\ge2\), the symmetric alphabet of size \(M=2N\) and \(p=(M-1)^{-1/2}\).
Use reduced words and write \(\widehat x\) for deletion of the last letter of a nonempty word.
Set \(w_e=M^{-1/2}\), \(w_x=p\) for \(x\ne e\), and define
\[
 J\delta_x=w_x\left(\sum_{a\text{ in the alphabet}}\delta_{xa}
                          -\mathbf1_{x\ne e}\delta_{\widehat x}\right),
\]
omitting the deletion term at \(e\).
The resulting vectors are normalized sums over disjoint sets of children.
Thus \(J\) is an isometry.
Since \(J\) increases length by one, the intersection of the ranges of all its powers is zero.
By the same orthogonal decomposition as for the shift,
\[
           \ell^2(F_N)=\bigoplus_{r\ge0}J^r D,\qquad D=\ker J^* .
\]

Fix \(h\) and let \(Q_h\) project onto the basis elements indexed by the prefixes of \(h^{-1}\), including \(e\).
Equivalently \(|hx|=|h|-|x|\) on this chain.
For \(i\ge0\),
\[
                         \|Q_h J^i\|\le p^i .                     \tag{11}
\]
Indeed each prefix of length at least \(i\) has a unique ancestor \(i\) steps back, the ancestors have distinct lengths and the coefficient of each is at most \(p^i\).
The defect \(D_h=\lambda_hJ-J\lambda_h\) is zero on all inputs off this chain, because a surviving suffix keeps the last letter unchanged.
For \(x\) on the chain and \(v=hx\),
\[
 D_h\delta_x
   = (w_x/w_v-1)J\delta_v+
       w_x\left(\mathbf1_{v\ne e}\delta_{\widehat v}
                     -\mathbf1_{x\ne e}\delta_{h\widehat x}\right).
\]
Here \(v\) runs through the prefixes of \(h\) in reverse length order.
The two deletion terms correspond to its adjacent positions when present.
Hence \(D_h=A+JB_0\) where \(A,B_0\) both map the \(Q_h\) chain into the \(Q_{h^{-1}}\) chain and vanish on its input complement.
Each of the two weighted shifts making up \(A\) has norm at most \(p\).
Also \(\|B_0\|\le p^2\), since the larger weight ratio is \(\sqrt{1+p^2}\).
Using (11) at both ends gives
\[
              \|J^{*r}D_hJ^i\|\le 3p^{r+i+1}
                             \qquad(r,i\ge0).                      \tag{12}
\]
For \(JB_0\) with \(r\ge1\) use \(J^{*(r-1)}B_0\), and for \(r=0\) use \(p^2\le p\).

In the orthogonal decomposition above write
\[
                 T_{kl}=P_D J^{*k}\lambda_h J^l|_D ,
\]
where \(P_D\) is orthogonal projection onto \(D\).
For \(k,l\ge1\), subtracting \(T_{k-1,l-1}\) and applying (12) gives
\[
                \|T_{kl}-T_{k-1,l-1}\|\le3p^{k+l}.
\]
For \(l\ge1\), \(P_DJ=0\) and (12) give \(\|T_{0l}\|\le3p^l\).
Taking adjoints with \(h^{-1}\) gives \(\|T_{l0}\|\le3p^l\).
Summing along each diagonal bounds every diagonal difference \(T_{kk}-T_{00}\) by \(3p^2/(1-p^2)\) in norm, and every block with \(|k-l|=j>0\) by \(3p^j/(1-p^2)\).
A matrix supported on one diagonal has norm bounded by the supremum of its block norms.
Consequently
\[
       \left\|\lambda_h-I_{\ell^2(\mathbb N_0)}\bar\otimes T_{00}\right\|
             \le \frac{3}{1-p^2}\left(p^2+\frac{2p}{1-p}\right).    \tag{13}
\]
The bound is uniform in \(h\).

Choose any unitary between \(j\) and \(k\) copies of \(\ell^2(\mathbb N_0)\), and tensor it with the identity of \(D\).
It intertwines the corresponding copies of the comparison operators in (13) exactly.
The error for the regular representations is at most twice (13), which is less than \(\varepsilon\) for large \(N\).

Finally \(F_2=\langle a,b\rangle\) contains \(F_N\) generated by \(a^i b a^{-i}\) for \(1\le i\le N\).
Indeed after grouping adjacent equal-generator powers, successive nonzero powers of \(b\) are separated by nonzero powers of \(a\).
Use representatives \(r\) of the cosets \(rF_N\) and use the same unitary on every coset block, identifying \(rx\) with \(x\).
A left translation by \(g\) permutes the coset blocks and acts from the \(r\) block to the \(r'\) block by the left translation \(r'^{-1}gr\in F_N\).
The error on the whole sum is bounded by the same uniform error on the blocks.
This proves (6).

### Scope and source checks

The comparison leaves the general bounded-cocycle question open.
Even for a cocycle taking only zero and one, we have no proof that the partition argument covers every diffuse part arising from a group ring matrix.
A proof from the Hardy construction alone would have to use more than the uniform continuity estimate tested by (6).
There is no conclusion about exceptional characters at which the embedding supplied by \(\Theta\) may fail.

For the standard factorization I checked the title and pp. 4–6 and 12 of the [33-page author survey](../audits/literature/DR10/readme.md), including the shift formulation, the degree assertion and the inner and outer spaces.
For the comparison with non-rigidity I checked the title and the statement on printed p. 123 of the [journal version](../audits/literature/BOT13/readme.md#yin).
These are attributions and comparisons.
No proof of a result from those sources is required as an additional input here.

## Current assessment

[Selected decision](#decision-reviewed-hardy-dimensions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T22:08 |
| status | open |
| reason | The shift construction, the dimension comparison, the diffuse obstruction and the free group example await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All five parts, the central Fourier application and the stated limits of the kernel test. |
| argument | [Argument](#argument) | Frame and shift identities, ordered spectral coordinates, change of parameter, diffuse obstruction, ordinary representations and the construction on the free groups. |
| support | [DR10, §4](../literature/pdf/DR10--author-survey.pdf#page=12) | The standard inner-outer factorization and its Hilbert spaces, proved here at the needed scope. |
| support | [DR10, §2](../literature/pdf/DR10--author-survey.pdf#page=4) | The shift and polynomial degree conventions, including Lemma 2.4 on p. 6. |
| support | [BOT13](../audits/literature/BOT13/readme.md#yin) | Comparison with Theorem 4.6 on deformations to irreducible representations. |

### Decision reviewed-hardy-dimensions

| Field | Value |
| --- | --- |
| date | 2026-12-21T22:13 |
| status | proved |
| reason | I accept the representation, comparison and obstruction statements after checking the shift argument, both phases of the frame calculation, the free group estimates and the independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All five parts, the central Fourier application and the stated limits of the kernel test. |
| argument | [Argument](#argument) | Frame and shift identities, ordered spectral coordinates, change of parameter, diffuse obstruction, ordinary representations and the construction on the free groups. |
| support | [DR10, §4](../literature/pdf/DR10--author-survey.pdf#page=12) | The standard inner-outer factorization and its Hilbert spaces, proved here at the needed scope. |
| support | [DR10, §2](../literature/pdf/DR10--author-survey.pdf#page=4) | The shift and polynomial degree conventions, including Lemma 2.4 on p. 6. |
| support | [BOT13](../audits/literature/BOT13/readme.md#yin) | Comparison with Theorem 4.6 on deformations to irreducible representations. |
| review | [R1119](../audits/reviews/Yin_R_A1119_v1.md#finding) | All five parts, the central Fourier application and the scope of the diffuse obstruction. |
