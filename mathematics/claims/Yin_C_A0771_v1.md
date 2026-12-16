---
author: Yin
---

# Square-zero elements in a prime image of a group algebra and in the algebra of absolutely summable series

On 16 December 2026 UTC a delegated researcher for Yin considered the following question for [the amenable zero-divisor problem](../tasks/Yin_T_A0002_v2.md#contract).
Can the [ideal tests](Yin_C_A0425_v1.md#consequences-at-a-group-quotient), the matrix idempotent trace formula and the [resolvent estimates](../ledger/Yin_L_A0095_v1.md#formal-noncommutative-rational-series-exploration) together exclude a square-zero scalar?
The [earlier prime examples](../ledger/Yin_L_A0087_v1.md#route-consequence) distinguish a faithful representation of group elements from a faithful representation of their linear span.
Here the group itself is torsion-free and virtually abelian, and the image also satisfies the integral determinant bound.
Taking two copies of the same representation detects the nonzero square in the original group basis.
A second example on the same group keeps that basis and the group trace throughout, at the cost of infinite support.

## Statement

There is a fixed finitely generated torsion-free virtually abelian group \(G\) with finite abelianization and the following properties.
It has a normal translation subgroup \(T=\langle x_1,\ldots,x_7\rangle\simeq\mathbb Z^7\) with quotient \(H=\mathbb F_2^3\) and representatives \(g_h\) as in the [affine construction](#the-affine-group-and-its-normal-subgroups).
Write \(x^v=\prod_i x_i^{v_i}\) for \(v\in\mathbb Z^7\).
Write \(\tau_G\) for the group trace, given by the coefficient of the identity, and \(\lambda\) for the left regular representation generating the group von Neumann algebra \(\mathcal N(G)\).
For every nontrivial normal subgroup \(N\) of \(G\) with \(G/N\) torsion-free write
\[
 I_N=\ker(\mathbb C[G]\longrightarrow\mathbb C[G/N]),\qquad
 J_N=\ker(\ell^1(G)\longrightarrow\ell^1(G/N)).
\]
The second map sums coefficients on each coset.
All ideal powers below are algebraic, with positive integer exponents.
We allow \(N=G\).

### A finite sum and its image

For every integer \(M\ge1\) and every finite \(E\subseteq G\) there are a unitary representation \(\rho\) of \(G\), a faithful tracial state \(\tau\) on \(\mathcal B=C^*(\rho(G))\), and \(D\in\mathbb Z[G]\) whose support generates \(G\).
Put \(\mathcal A=\rho(\mathbb C[G])\), \(d=\rho(D)\) and \(\varphi(g)=\tau(\rho(g))\).

1. The group map is injective and \(\varphi=\tau_G\) on \(E\).
   The complex algebra \(\mathcal A\) is prime, so \(a\mathcal A b=0\) implies \(a=0\) or \(b=0\).
   Augmentation induces a character \(\epsilon\) of \(\mathcal B\).
   Every matrix idempotent \(p\in M_n(\mathcal B)\) satisfies
   \[
        (\operatorname{Tr}_n\otimes\tau)(p)
                =\operatorname{rank}_{\mathbb C}\epsilon_n(p),             \tag{1}
   \]
   with the unnormalized matrix trace and entrywise augmentation.
   In particular \(\mathcal B\) has only the two trivial scalar idempotents.
2. For every rectangular matrix \(B\) over \(\mathbb Z[G]\) with \(n\) columns, write \(\nu_B\) for the spectral measure of \(|\rho(B)|=(\rho(B)^*\rho(B))^{1/2}\) under \(\operatorname{Tr}_n\otimes\tau\).
   Then
   \[
                         \int_{(0,\infty)}\log t\,d\nu_B(t)\ge0.            \tag{2}
   \]
   This determinant convention omits zero, including when the entire matrix vanishes.
3. We have \(D^2\ne0\), whereas \(d\ne0\) and \(d^2=0\).
   The lift \(D\) belongs to every \(I_N^M\) above.
   For \(N=\langle x_i\rangle\), \(1\le i\le7\), the quotient \(G/N\) is torsion-free and \(D\notin I_N^{M+1}\).
   In \(\mathcal A\), for **every** proper two-sided ideal \(K\) with \(\mathcal A/K\) a domain, \(d\in K^q\) for all \(q\ge1\).
   A domain here is a nonzero complex algebra in which the product of two nonzero elements is nonzero, without a commutativity assumption.
4. On finite sums put
   \[
       \Delta_\rho(B)=\sum_g b_g\,\rho(g)\otimes\rho(g)
                \qquad\left(B=\sum_g b_g g\right).
   \]
   With the product trace on the tensor factors, for every \(B\in\mathbb C[G]\),
   \[
      \|\Delta_\rho(B)\|_{2,\tau\otimes\tau}^2
        =\tfrac78\|B\|_{2,\tau_G}^2+\tfrac18\|\rho(B)\|_{2,\tau}^2 .       \tag{3}
   \]
   In particular \(\Delta_\rho(D)^2\ne0\), so this diagonal representation of the group algebra cannot factor through \(\mathcal A\).

### An absolutely summable series

For each integer \(r\ge2\) there is \(D_\infty\in\ell^1(G)\) of infinite support generating \(G\), with coefficients in one cyclotomic field depending on \(r\).
The coefficient of \(x^n g_h\) is \(O_r(\prod_{i=1}^7(1+|n_i|)^{-r})\) for all \(h\in H\) and \(n\in\mathbb Z^7\).
We have \(D_\infty\ne0\), \(D_\infty^2=0\) and \(D_\infty\in J_N^q\) for all the indicated \(N\) and every \(q\ge1\).
Using the diagonal formula above with \(\rho=\lambda\), the series \(\Delta_\lambda(D_\infty)\) converges in operator norm and has square zero.
It has infinite tensor rank, in the sense that it does not belong to \(\mathcal N(G)\otimes\mathcal N(G)\) inside the von Neumann tensor product.
For every \(B\in\mathbb C[G]\), \(\Delta_\lambda(B)\) has tensor rank \(|\operatorname{supp}B|\).

### Spectral conclusions in both cases

Take \(a=d\) in \((\mathcal B,\tau)\) or \(a=\lambda(D_\infty)\) in \((C_r^*(G),\tau_G)\), and denote the respective trace by \(\omega\).
Then
\[
 \begin{split}
    \sigma(a^*a)&=[0,\|a\|^2],\\
    \omega(\mathbf1_{(0,\infty)}(a^*a))&=
    \begin{cases}1/8&\text{in the first case},\\4^{-7}&\text{in the second case}.\end{cases}
 \end{split}                                                            \tag{4}
\]
In the first case \(\|a\|^2\ge28\).
In the second case with \(r\ge3\), \(\|a\|<1\) and the integral of \(\log t\) against the spectral measure of \(|a|\) on \((0,\infty)\) is finite and strictly negative.
The spectral projections here and below are taken in the tracial von Neumann algebra.
In both cases the kernel projection has distance \(1/2\) in operator norm from the respective \(C^*\)-algebra.
For \(y_\eta=\eta(\eta+a^*a)^{-1}\) one has
\[
    \|y_\eta-y_\eta^2\|=\tfrac14\quad(0<\eta\le\|a\|^2),\qquad
    \omega(y_\eta-y_\eta^2)=O_a(1/|\log\eta|)\quad(\eta\downarrow0).       \tag{5}
\]
Also the elements \(T_a^n(a)\), \(n\ge0\), are linearly independent, where \(T_a(b)=\tfrac12[[a,a^*],b]\).

## Argument

### The affine group and its normal subgroups

Let \(H=\mathbb F_2^3\), identifying \(1,\ldots,7\) with the nonzero three-bit vectors in binary.
Use the dot product modulo two and put \(s_i(h)=(-1)^{i\cdot h}\).
Choose linear forms \(\ell_i(h)=b_i\cdot h\) with
\[
              (b_i)_{i=1}^7=(4,4,1,3,2,3,1).
\]
On \(\mathbb R^7\) let \(x_i\) translate by the \(i\)-th unit vector and put
\[
     g_h(t)_i=s_i(h)t_i+\tfrac12\ell_i(h),\qquad h\in H ,
\]
using \(0,1\) for the values in the translation part.
Let \(T=\langle x_1,\ldots,x_7\rangle\) and \(G=\langle T,g_h:h\in H\rangle\).
Conjugation by \(g_h\) takes \(x_i\) to \(x_i^{s_i(h)}\).
Modulo integer translations, the signs in front of half-integers do not matter, so \(g_hg_k\in Tg_{h+k}\).
The linear parts are distinct.
Thus \(T\simeq\mathbb Z^7\), \(G/T\simeq H\) and \(g_0=1\).
In particular \(G\) is amenable.
Indeed the sets \(\{x^v g_h:v\in[-n,n]^7\cap\mathbb Z^7,\ h\in H\}\) form a left Følner sequence since each fixed left multiplier permutes the cosets and acts on each box by signs and a fixed translation.

For each \(i\), the common kernel of \(i\cdot h\) and \(\ell_i(h)\) has just one nonzero vector.
These vectors in order are \(2,1,4,3,5,7,6\).
For \(h\ne0\), the three nonzero vectors orthogonal to \(h\) index the three fixed coordinates.
Since the displayed list is a permutation, exactly one of these coordinates has \(\ell_i(h)=0\) and the other two have bit one.
The square of \(x^v g_h\) translates by \(2v_i+\ell_i(h)\) in the fixed coordinates and by zero in the others.
When \(h\ne0\) at least one odd coordinate survives even after killing any one subgroup \(\langle x_i\rangle\).
The remaining translation group is free abelian, proving torsion-freeness both before and after this quotient.
Every \(x_i\) is conjugate to its inverse and every \(g_h^2\) is a translation, so the abelianization is finite.

Any \(N\ne1\) as in the statement contains a nonzero translation \(x^v\), by squaring an element outside \(T\) if necessary.
For an index with \(v_i\ne0\), normality and orthogonality of the signs give
\[
              \prod_{h\in H}(g_h x^v g_h^{-1})^{s_i(h)}
                         =x_i^{8v_i}\in N .
\]
As \(G/N\) is torsion-free, \(x_i\in N\).
We will use this one coordinate for both ideal tests.

### The subtori and the group trace

Fix a large odd integer \(L>60\) and put
\[
    L_i=L+2i,\qquad v_h=(s_i(h)L_i)_{i=1}^7,\qquad m_h=x^{v_h}.
\]
Identify \(\widehat T\) with \(\mathbb T^7\), writing \(z_i=\chi(x_i)\) for a character \(\chi\).
Let
\[
 X_h=\{\chi:\chi(m_h)=1\},\qquad X=\bigcup_{h\in H} X_h,\qquad
 \mu=\tfrac18\sum_{h\in H}\mu_h ,
\]
where \(\mu_h\) is Haar probability on \(X_h\).
Each \(v_h\) is primitive since consecutive absolute entries are odd and differ by two.
An integral unimodular change of variables taking \(v_h\) to a coordinate vector identifies \(X_h\) with \(\mathbb T^6\).
In particular a monomial restricts to one there precisely when its exponent belongs to \(\mathbb Z v_h\).
Distinct sign rows agree in three coordinates and disagree in four.
Thus the vectors are pairwise nonproportional and two different subtori intersect in a Haar null set of each.
Their union is connected since they all contain the trivial character.
The action of \(k\in H\) on \(\widehat T\) by the signs sends \(X_h\) onto \(X_{h+k}\) and preserves \(\mu\).

Use the eight-dimensional space
\[
       V_\chi=\mathbb C[G]\otimes_{\mathbb C[T]}\mathbb C_\chi
\]
with orthonormal basis \(g_k\otimes1\), where \(\mathbb C_\chi\) is the one-dimensional left module specified by \(\chi\).
Left multiplication gives unitary matrices \(\rho_\chi(g)\) with one Laurent monomial in each row and column.
Translations act diagonally with entries \((k\chi)(x^v)\) in position \(k\).
Let \(\rho\) be this continuous field on \(X\), acting by multiplication on \(L^2(X,\mu,\mathbb C^8)\).
On its \(C^*\)-algebra take \(\tau=\int_X\operatorname{Tr}_8/8\,d\mu\).
Since \(\mu\) has full support, the operator norm is the supremum of the fiber norms and \(\tau\) is faithful.
In particular all fields in \(\mathcal B\) are continuous and evaluation at any point is well-defined.
At the trivial character the matrices act by the left regular representation of \(H\), whose trivial summand gives \(\epsilon\).

The trace vanishes outside \(T\) because the induced permutation has no fixed point there.
On \(T\) the invariance of \(\mu\) and integration of characters give
\[
             \varphi(x^v)=\tfrac18\#\{h:v\in\mathbb Z v_h\}.              \tag{6}
\]
It equals one only at the identity and otherwise takes values in \(\{0,1/8\}\).
This proves injectivity on group elements.
Choose \(L\) larger than the absolute coordinates occurring in \(E\cap T\) to obtain the required agreement.
For this choice \(\varphi(m_0)=1/8\) still differs from \(\tau_G(m_0)=0\).

Pointwise on \(G\), equation (6) gives \(\varphi^2=\tfrac78\mathbf1_{\{1\}}+\tfrac18\varphi\).
Expanding the norm of the sum defining \(\Delta_\rho(B)\) evaluates this identity at \(g^{-1}g'\) with weights \(\overline{b_g}b_{g'}\).
This proves (3).

### Ranks of idempotents on the eight summands at the trivial character

Fix a matrix idempotent \(p\) over \(\mathcal B\).
The rank of its evaluation on \(V_\chi^n\) is constant on \(X\) since it is the trace of a continuous matrix idempotent.
At the trivial character let \(r_\psi\) be the rank on the summand of character \(\psi\in\widehat H\).
Each summand is invariant under \(p\) because the matrices there are limits of matrices over the abelian group algebra of \(H\).

Fix \(h\ne0\) and two coordinates \(j,k\) fixed by \(h\) with \(\ell_j(h)=1\), \(\ell_k(h)=0\).
The loop
\[
        z_j=t^{L_k},\qquad z_k=t^{-L_j},\qquad z_i=1\ (i\ne j,k),
                              \qquad |t|=1
\]
is in \(X_0\), and \(h\) fixes every character on this loop.
For a general \(\chi\), right multiplication by \(g_h\) identifies \(V_{h\chi}\) with \(V_\chi\) as left modules, since \(x^v g_h=g_h\,x^{(s_i(h)v_i)_i}\).
Along the loop it therefore acts on \(V_\chi\), commutes with every left multiplication and has square \(\chi(g_h^2)=t^{L_k}\).
In the given bases it is a continuous unitary.
As \(t=e^{i\theta}\) runs once round the circle its two eigenvalue branches \(\pm e^{iL_k\theta/2}\) exchange because \(L_k\) is odd.
On the interval \(0\le\theta\le2\pi\) the projection onto the branch starting at one is half the sum of the identity and this right multiplication times \(e^{-iL_k\theta/2}\).
The projection commutes with \(p\) after amplification, so the rank of their product is constant.
Comparing the endpoints gives
\[
                 \sum_{\psi(h)=1} r_\psi=\sum_{\psi(h)=-1} r_\psi .
\]
Since this holds for all \(h\ne0\), character orthogonality makes every \(r_\psi\) equal to the rank at the trivial summand.
The full rank is eight times that rank, proving (1).
For \(n=1\), a fiber idempotent of rank zero or eight is zero or the identity.
The same proof works over the entire torus, with Haar probability, since it contains all the loops.

The full torus representation is the left regular one after the Fourier transform on the right translation coordinates \(g_k x^v\).
Indeed \(\delta_{g_k x^v}\) goes to the \(k\)-th basis vector times \(\chi(x^v)\), which intertwines left multiplication, and the character basis is orthonormal and complete.
This is the left convolution version of the [abelian Fourier convention in Den09](../audits/literature/Den09/Yin_U001.md#group-fourier-convention).
The integrated normalized matrix trace is \(\tau_G\), by the same computation as (6) on the full torus.
The loop argument over the full torus gives (1) for \(C_r^*(G)\) with \(\tau_G\) and excludes nontrivial scalar projections there.
Restriction to \(X\) realizes \(\mathcal B\) as a quotient of \(C_r^*(G)\).

### Integral matrices

On each \(X_h\) the entries of \(\rho_\chi(B)\) are integral Laurent polynomials in six variables by the unimodular parametrization.
For a nonzero integral Laurent polynomial \(P\) on a torus, the integral of \(\log|P|\) is finite and nonnegative.
To see this, remove monomial factors and use the [one-variable Jensen formula](../audits/literature/Den09/Yin_U001.md#mahler-measure) in the last variable.
It bounds the integral from below by the logarithm of the absolute value of the leading coefficient at each point where that coefficient is nonzero.
Induction from a nonzero constant integer makes this exceptional zero set null and the lower bound integrable.
The positive part is bounded on the torus, so integrating the negative part gives the assertion.

If the generic rank on \(X_h\) is \(k>0\), choose a nonzero minor of size \(k\).
Its zero set is null by the preceding calculation and larger minors vanish identically.
Almost everywhere the product of the \(k\) positive singular values is the norm of the \(k\)-th exterior power, which dominates the absolute value of the chosen minor.
Taking logarithms and integrating proves a nonnegative bound for the sum of the logarithms of the positive singular values.
Rank zero contributes zero.
Division by eight for the internal matrix trace and averaging over the subtori give (2).
The [unmodified determinant in Den09](../audits/literature/Den09/Yin_U001.md#fk-determinant) would also count the mass at zero.

### The finite sum and primeness

Define the Laurent polynomial and group ring element by
\[
    f=\left(1+2\sum_i x_i\right)
        \prod_i(x_i^{-1}-1)^M \prod_{h\ne0}(m_h-1),\qquad
    D=f\sum_{h\ne0} g_h .                                                 \tag{7}
\]
For \(h\ne0\) the total degree of \(m_h\) is at most \(-L+56<-1\), since three signs are positive and four negative.
Consequently in \(f\) the coefficients of \(1\) and of each \(x_i\) are \(1-14M\) and \(2\), respectively, times the same sign \((-1)^{7M+7}\).
Indeed for the constant term the only contributions beyond the constant factors come from \(2x_i\) paired with a single \(x_i^{-1}\).
The support of \(D\) contains \(g_h\) and \(x_i g_h\) for every \(h\ne0\) and all \(i\).
It generates \(G\).

Write \(h(f)=g_h f g_h^{-1}\).
On \(X\) the restriction of \(f\) vanishes on every \(X_h\) with \(h\ne0\).
On \(X_0\) it is a nonzero Laurent polynomial.
Indeed no \(x_i\) or \(m_h\) for \(h\ne0\) restricts to the constant one, and \(1+2\sum_i x_i\) takes the value \(15\) at the trivial character.
Thus \(f h(f)=0\) on \(X\) for every \(h\ne0\), including all the intersections of the subtori.
The matrix \(\rho_\chi(f)\) has exactly one nonzero diagonal entry almost everywhere, in position \(k\) for \(\chi\in X_k\).
For \(d=\rho(D)\) we obtain
\[
                          d^2=0,\qquad dd^*=7\rho(ff^*)\ne0 .             \tag{8}
\]
In the first product every summand contains \(f h(f)\).
In the second product cross terms contain \(f (h+k)(f^*)\) for \(h\ne k\), and the seven equal-index terms give (8).

In the original group algebra, the \(T\)-coset coefficient of \(D^2\) is the Laurent polynomial
\[
                          \sum_{h\ne0} f h(f)g_h^2 .                     \tag{9}
\]
Set all \(x_i=t>1\) in (9).
The first factor in (7) stays positive under every sign change.
The inverse monomial factors contribute signs \((-1)^{7M}\) in \(f\) and \((-1)^{3M}\) in \(h(f)\).
The seven factors involving \(m_k-1\) are negative in \(f\).
In \(h(f)\) one becomes \(m_0-1>0\), and six are negative.
Each \(g_h^2\) evaluates to a positive monomial.
Thus every summand is strictly negative, proving \(D^2\ne0\).
In particular (3) applied to \(D^2\) gives
\[
                 \|\Delta_\rho(D)^2\|_2^2=\tfrac78\|D^2\|_{2,\tau_G}^2>0 .
\]

To see primeness, restrict the algebraic image to \(X_0\).
The identifications by right multiplication give equivalent representations at \(\chi\) and \(k\chi\) for each \(k\in H\).
Thus a matrix field in the image vanishing identically on \(X_0\) vanishes everywhere on \(X\).
The restriction embeds \(\mathcal A\) into \(M_8(\mathcal K)\), where \(\mathcal K\) is the fraction field of the Laurent ring of \(X_0\).
The \(\mathcal K\)-linear span is a subalgebra containing all diagonal matrix units, using \(f\) and its conjugates and dividing by their nonzero entries.
Multiplication by the matrices of \(g_h\) then supplies all matrix units.
If \(a\mathcal A b=0\), it follows that \(aM_8(\mathcal K)b=0\), which proves the assertion for \(\mathcal A\).
No primeness assertion for the norm closure is needed.

### Which powers vanish

If \(G/N\) is torsion-free with \(N\ne1\), some \(x_i\) lies in \(N\).
The factor \((x_i^{-1}-1)^M\) proves \(D\in I_N^M\).
For \(N=\langle x_i\rangle\) the ideal is \((x_i-1)\mathbb C[G]=\mathbb C[G](x_i-1)\), by evaluating \(x_i=1\) on each coset and using conjugation by signs.
Its \(q\)-th power is \((x_i-1)^q\mathbb C[G]\).
After division by \((x_i-1)^M\) the specialization of \(f\) at \(x_i=1\) is nonzero.
The divided factor specializes to \((-1)^M\), the other inverse factors are nonzero Laurent polynomials and each \(m_h\) still has six nonzero exponents.
The first factor in (7) still takes value \(15\) at the trivial character.
The different \(g_h\) remain in different cosets of the image of \(T\).
Hence the order for this subgroup is exactly \(M\).

Now let \(K\) be a proper two-sided ideal of \(\mathcal A\) with domain quotient.
In \(\mathcal A\) one has
\[
                       \prod_{h\in H}(\rho(m_h)-1)=0 .
\]
In the quotient some \(m_h\) maps to one, and conjugation forces all of them to map to one.
By sign orthogonality \(\prod_h m_h^{s_i(h)}=x_i^{8L_i}\).
The images of translations have finite order, as do all group images since \(G/T\) has exponent two.
An element of finite multiplicative order in a complex domain is a scalar root of unity, by factoring the polynomial \(t^n-1\) over the central copy of \(\mathbb C\).
Thus the quotient map on group elements is a character \(\gamma:G\longrightarrow\mathbb C^\times\), and \(K\) is spanned by \(\rho(g)-\gamma(g)\).

In \(K/K^2\) the map \(g\mapsto\gamma(g)^{-1}\rho(g)-1\) modulo \(K^2\) is additive under group multiplication.
The finite abelianization forces it to vanish.
It follows that \(K=K^2\), and \(d\in K\) by (8), proving \(d\in K^q\) for every \(q\).
The vanishing product of the eight factors above is specific to the image.
In \(\mathbb C[T]\) the product of the eight Laurent factors is nonzero.

### A series in the regular representation

Fix \(r\ge2\), \(\delta=\pi/(4r)\), \(\alpha=\pi/8\) and \(\beta=5\pi/8\).
Let \(u\) be the \(r\)-fold convolution of \(\mathbf1_{[0,\delta]}\) on \(\mathbb R\) with respect to Lebesgue measure.
On \(0\le\theta\le2\pi\) set
\[
          b(\theta)=2\pi\bigl(u(\theta-\alpha)-u(\theta-\beta)\bigr)
\]
and extend periodically.
Successive integrations over intervals of length \(\delta\) show that \(u\) is continuous, piecewise polynomial, supported on \([0,r\delta]\) and strictly positive on its interior.
The two translates have disjoint supports inside \((0,\pi)\), each of length \(\pi/4\).
With expansion in \(e^{in\theta}\) and normalized circle measure, the Fourier coefficients are
\[
 \widehat b(0)=0,\qquad
 \widehat b(n)=(e^{-in\alpha}-e^{-in\beta})
            \left(\frac{1-e^{-in\delta}}{in}\right)^r\quad(n\ne0),        \tag{10}
\]
where \(i=\sqrt{-1}\) in this formula.
The factor \(2\pi\) cancels the normalization in the integral, and the convolution was taken on the line before periodization.
The coefficients belong to \(\mathbb Q(e^{2\pi i/(16r)})\) and decay as \(O_r((1+|n|)^{-r})\).
In particular the Fourier series converges absolutely to \(b\).
The coefficients at \(1,2\) are nonzero, and those at \(1+16rj\) are nonzero for every integer \(j\ge0\).

Let \(F\in\ell^1(T)\) have Fourier transform \(\prod_{i=1}^7 b(\theta_i)\) for \(z_i=e^{\mathrm i\theta_i}\), and set
\[
                             D_\infty=F\sum_{h\ne0}g_h .
\]
The product of the seven coefficients in (10) gives the claimed field and decay on each nonidentity coset, with zero on \(T\).
The support is infinite.
Varying a single coordinate of the exponent from one to two while keeping the others at one supplies each translation generator as a quotient of two support elements.
The support then generates all of \(G\).
Every nonidentity element of \(H\) reverses at least one coordinate, so the support of the Fourier transform of \(F\) is disjoint from each nonidentity translate.
The calculation of (8) now takes place in \(\ell^1(G)\), giving
\[
                       D_\infty^2=0,\qquad D_\infty D_\infty^*=7FF^*\ne0 .
\]

For every \(q\ge1\) choose a smooth periodic function agreeing with \((e^{\mathrm i\theta}-1)^{-q}\) on the support of \(b\), by cutting it off near zero.
Its Fourier coefficients are absolutely summable by two integrations by parts.
Multiplying the \(i\)-th factor of the transform of \(F\) by this function and taking Fourier coefficients therefore gives \(F_i\in\ell^1(T)\) such that \(F=(x_i-1)^q F_i\).
Taking \(x_i\in N\) proves the assertion for \(J_N^q\).
This argument uses actual ideal products and requires no passage to a closed power.

The diagonal series is absolutely norm convergent and its multiplication respects convolution, giving \(\Delta_\lambda(D_\infty)^2=0\).
For any \(B=\sum_g b_g g\in\ell^1(G)\), slicing the first tensor factor by \(A\mapsto\tau_G(\lambda(g)^* A)\) produces \(b_g\lambda(g)\).
These are linearly independent as \(g\) runs over the support.
A sum of \(k\) elementary tensors has slice span of dimension at most \(k\).
The displayed expansion attains this bound for finite support, and the infinite support of \(D_\infty\) excludes every such finite representation.

### Spectra and the resolvent estimate

In the first representation, \(dd^*\) in (8) has just one nonzero eigenvalue almost everywhere and its normalized spectral measure is
\[
      \tfrac78\delta_0+\tfrac18(7|f|^2)_*\mu_0 .
\]
Indeed on \(X_k\) the entry in position \(k\) is obtained by applying the sign change \(k\) from \(X_k\) to \(X_0\).
The nonzero Laurent polynomial \(f|_{X_0}\) has integrable logarithm as above.
It vanishes at the trivial character, so the range of \(7|f|^2\) there is a nondegenerate interval starting at zero.
It also has maximum at least \(28\).
To see this, compare exponents by a real linear functional on \(\mathbb R^7/\mathbb R v_0\) taking distinct nonzero values on the seven coordinate vectors and nonzero values on each \(v_h\) for \(h\ne0\).
Such a choice avoids finitely many proper hyperplanes, since no indicated vector or difference of two coordinate vectors is proportional to \(v_0\).
The positive relation given by \(v_0\) forces the largest coordinate value to be positive.
In (7) the unique maximal term of the first factor has coefficient \(2\), and each remaining factor has unique maximal term of coefficient \(\pm1\).
Their product gives a Fourier coefficient of absolute value \(2\) on \(X_0\).
This is bounded by the supremum of \(|f|\).

For \(a=\lambda(D_\infty)\), the spectral measure of \(aa^*\) is the law of \(7\prod_i|b(\theta_i)|^2\) under Haar probability on the entire torus.
The measure of its nonzero set is \((2(\pi/4)/(2\pi))^7=4^{-7}\).
The function has interval range starting at zero.
On its nonzero set the logarithm is integrable since each one-variable piece is polynomial, with at worst integrable logarithmic singularities at the finitely many zeros of the nonzero pieces.
Moreover, convolution with the indicator of \([0,\delta]\) has operator norm at most \(\delta\) on bounded functions, giving \(\|u\|_\infty\le\delta^{r-1}\).
For \(r\ge3\) the disjoint supports therefore give
\[
              \|b\|_\infty\le2\pi\delta^{r-1}
              \le 2\pi(\pi/12)^2<1/2,\qquad
              \|a\|\le\sqrt7\,\|b\|_\infty^7<1 .
\]

In each representation the trace is faithful and the parameter measure has full support.
The continuous ranges give the full spectra, and \(a^*a\) and \(aa^*\) have the same trace distribution by cyclicity on powers and polynomial approximation.
This proves (4).
For the series with \(r\ge3\), the integral of \(\log t\) over the positive spectrum of \(|a|\) is half the corresponding integral for \(aa^*\), so it is finite and strictly negative.

For the kernel projection \(P\), the scalar \(1/2\) gives an upper bound of \(1/2\) for the distance.
If an element of the algebra were closer, its selfadjoint part would be closer too.
Its spectrum would be contained in the disjoint open intervals of radius \(1/2\) around zero and one by the resolvent norm bound for \(P\).
Both intervals would meet the spectrum by testing unit vectors in the kernel and range of the nontrivial projection \(P\).
Continuous functional calculus would then give a nontrivial projection in the algebra, contrary to (1) or its full torus proof.

Write \(\nu\) for the spectral probability of \(a^*a\).
The defect function \(\eta t/(\eta+t)^2\) attains \(1/4\) at \(t=\eta\), proving the norm assertion in (5).
For \(0<\eta<1\), integration over \(0<t<\sqrt\eta\) and \(t\ge\sqrt\eta\) gives
\[
       \omega(y_\eta-y_\eta^2)
       \le \tfrac14\nu((0,\sqrt\eta))+\sqrt\eta
       \le \frac{1}{2|\log\eta|}\int_{(0,1)}|\log t|\,d\nu(t)+\sqrt\eta .
\]
The logarithmic integrals just proved are finite.
Finally \(a^2=0\) gives \(T_a^n(a)=(aa^*)^n a\) by induction.
Any vanishing linear combination would give a polynomial \(p\) with \(p(aa^*)aa^*=0\) after multiplication by \(a^*\).
The interval spectrum forces \(p=0\).

## Limits of the two constructions

The integer sum (7) changes with \(M\) and \(L\).
One may prescribe a finite trace test and a finite order of vanishing before choosing the sum.
Agreement on that test need not extend to the products of its support elements.
Indeed (3) detects the lost coefficients of its square using two copies of the same representation.
The unrestricted vanishing in the domain quotients of the image uses the extra Laurent relation there.
The exact order on \(\langle x_i\rangle\) distinguishes this from the original group algebra.

The second construction satisfies the square-zero identity with the group trace and admits the genuine diagonal representation.
Its infinitely many nonzero Fourier coefficients exclude it from \(\mathbb C[G]\).
For \(r\ge3\), adjoining this series to the integral group ring would already violate the analogue of (2) on the series itself.
The two examples leave open whether exact cancellation in the group basis can coexist with finite nonempty support in [A0002](../tasks/Yin_T_A0002_v2.md#contract).
They concern the [analytic and ideal tests of S10](../strategies/Yin_S_A0010.md#route).
They do not address the [extension theorems of S15](../strategies/Yin_S_A0015.md#current-allocation), which use the original group algebra and an actual normal subgroup.
The calculation of (3) tests multiplication on the finite sum itself, beyond the [projection overlap estimates of L27](../ledger/Yin_L_A0027_v1.md#outcome-of-this-tensor-test).

## Assessment history

### Decision affine-models

| Field | Value |
| --- | --- |
| date | 2026-12-16T11:37 |
| status | open |
| reason | The two constructions and their distinct ideal, trace and support conclusions have a candidate argument awaiting review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite and infinite support assertions, the order of the choices, the matrix and spectral formulas (1)–(5) and the two diagonal representations. |
| argument | [Argument](#argument) | The affine extension, the quotient tests, the integral matrices, the rank calculation along the loops, both square calculations, the Fourier series and the spectral estimates. |
| dependency | [Den09, Section 1](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The one-variable Jensen formula including zeros on the circle, applied successively to integral Laurent minors on a torus with Haar probability. |
| support | [Den09, Fourier convention](../audits/literature/Den09/Yin_U001.md#group-fourier-convention) | The abelian Fourier transform and the inversion convention for right convolution, with the full left multiplication model given here. |
| support | [Earlier prime examples](../ledger/Yin_L_A0087_v1.md#route-consequence) | Comparison with the distinction between injectivity on a generating group and on its complex group algebra. |

### Decision reviewed-two-models

| Field | Value |
| --- | --- |
| date | 2026-12-16T11:51 |
| status | proved |
| reason | The diagonal tensor norm detects the failure of the lifted finite sum to have square zero. The series keeps exact multiplication under the regular trace but has infinitely many independent coefficient slices. Both constructions meet the stated ideal and spectral tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite and infinite support assertions, the order of the choices, the matrix and spectral formulas (1)–(5) and the two diagonal representations. |
| argument | [Argument](#argument) | The affine extension, the quotient tests, the integral matrices, the rank calculation along the loops, both square calculations, the Fourier series and the spectral estimates. |
| dependency | [Den09, Section 1](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The one-variable Jensen formula including zeros on the circle, applied successively to integral Laurent minors on a torus with Haar probability. |
| support | [Den09, Fourier convention](../audits/literature/Den09/Yin_U001.md#group-fourier-convention) | The abelian Fourier transform and the inversion convention for right convolution, with the full left multiplication model given here. |
| support | [Earlier prime examples](../ledger/Yin_L_A0087_v1.md#route-consequence) | Comparison with the distinction between injectivity on a generating group and on its complex group algebra. |
| review | [R723](../audits/reviews/Yin_R_A0723_v1.md#finding) | Independent review of the two examples, all formulae and their limits for the amenable domain question. |

## Current assessment

[Selected decision](#decision-reviewed-two-models)
