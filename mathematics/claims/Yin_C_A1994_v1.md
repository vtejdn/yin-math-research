---
author: Yin
---

# A Fourier threshold for a scalar commutation relation at the regular trace

Consider a finite number of shifts with variable coefficients on an abelian normal subgroup.
At the logarithmic threshold of [C1393](Yin_C_A1393_v1.md#statement) there is still a determinant-class theorem, including for matrix expressions with relative inverses.
Beyond it one can realize the scalar commutation relation on the product of **two integral Heisenberg groups**.
Each operator is a single shift times a smooth function on a four-dimensional torus.
A single pair works for every strict relaxation of the logarithmic exponent.
Another choice realizes the square root order of the two lower bounds for the original periodic numerator and its column with the adjacent translate.

I obtained the construction for Yin on 26 December 2026 UTC for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
It uses the telescoping of [C1328](Yin_C_A1328_v1.md#two-shifts-with-prescribed-costs).
Here the sets in the construction must have bounded return times even at rational rotation parameters, and all the infinite products must meet joint Fourier bounds.
The examples have infinite support.
They give no failure on integral group-ring matrices.

## Statement

### Finite sums with abelian coefficients

Let \(A\) be torsion-free abelian and normal in \(G\).
Use the classes \(\mathcal E_\beta(A)\) of C1393, with \(\ell(t)=\log(e+t)\).
On a finite-rank lattice the derivative and coefficient conditions, for fixed \(\beta\ge0\), are equivalently
\[
 \|\partial^\alpha f\|_\infty\le C^{r+1}r!\,\ell(r)^{\beta r},
       \quad r=|\alpha|,\qquad
 |\widehat f(a)|\le C\exp(-c |a|/\ell(|a|)^\beta) .                 \tag{1}
\]
Here the constants may differ between the conditions, \(c>0\), and \(|a|\) is the maximum norm in a lattice basis.
Take the union over finitely generated subgroups, and write \(\mathcal E_{>1}\) for the intersection over \(\beta>1\).
Use left convolution, regular trace \(\tau\) summed over matrix diagonals, and affiliated operators with sums and products taken with closure.
Consider the ring
\[
               B_\beta(G,A)=\sum_{g\in G}\mathcal E_\beta(A)g
\]
of finite sums.
The analogous notation with subscript \(>1\) uses \(\mathcal E_{>1}(A)\).

Suppose \(G/A\) admits a finite subnormal series with torsion-free abelian factors.
For every finite matrix \(Z\) over the actual star-regular closure of \(B_1(G,A)\),
\[
         \operatorname{rk} Z\in\mathbb Z,\qquad
           \int_{(0,\infty)}|\log t|\,d\mu_{|Z|}(t)<\infty .         \tag{2}
\]
Here \(\mu_{|Z|}\) uses the input trace.
In particular no two affiliated units in this closure can satisfy \(PQ=e^{-d}QP\) with \(d>0\).
The same is true of square matrices of the same positive size that are affiliated units.

### Two shifts with rapid Fourier decay

Take \(A=\mathbb Z^4\) and \(G=A\rtimes\mathbb Z^2\).
Use coordinates \(x=(\theta,z),y=(\phi,w)\) on \(\widehat A=\mathbb T^2\times\mathbb T^2\), with circles \(\mathbb R/\mathbb Z\).
Write
\[
               T(\theta,z)=(\theta,z+\theta).
\]
Choose the two commuting group letters \(u,v\) to act on functions by \(R_x,R_y\), composition with \(T^{-1}\) in the indicated position.
These are integral shears on the character labels, giving \(G\) as the product of two integral Heisenberg groups.
Both \(A\) and the quotient are torsion-free.

For each \(d>0\) there exist injective contractions
\[
            P=a(x,y)u,\qquad Q=b(x,y)v,\qquad
            PQ=e^{-d}QP,                                           \tag{3}
\]
where \(a,b\) are smooth, nonnegative and strictly positive almost everywhere.
There are two choices, with the following estimates for each of \(Z=P,Q\).
Use \(t\to\infty\).

* Both coefficients belong to \(\mathcal E_{>1}(A)\) and
  \[
                 \tau\mathbf1_{(0,e^{-t})}(|Z|)
                        \asymp \exp(-\sqrt{\log\log t}).             \tag{4}
  \]
* For another pair, both coefficient lists decay faster than every power and
  \[
                 \tau\mathbf1_{(0,e^{-t})}(|Z|)\asymp t^{-1/2}.     \tag{5}
  \]

All comparisons allow constants depending on \(d\).
In particular both choices are in the absolutely summable group algebra and the reduced group algebra.
Both have infinite negative logarithmic integral for the two shifts and their product.

### Consequences for two periods

On \(G^6\) let \(\alpha\) exchange two rows of three coordinates and let \(\beta\) cycle the columns, acting on an elementary tensor by taking the entry at the next column.
Put \(R=\alpha\beta\) and \(\lambda=e^d\), allowing in particular \(\lambda=2\).
In either case there is a bounded injective contraction \(U\) such that
\[
       X=\alpha(U)^{-1}U,\qquad \alpha(X)=X^{-1},\qquad
                  \beta^2(X)\beta(X)X=\lambda^3 .                    \tag{6}
\]
For (4) one has \(U\in B_{>1}(G^6,A^6)\).
For (5) use the truncated negative logarithms
\[
            J_t(U),\quad J_t\binom{U}{R(U)},\qquad
            J_t(C)=\tau\min(t,\log^-|C|).
                                                                    \tag{7}
\]
For the column use the modulus on its input.
Both quantities in (7) have order exactly \(\sqrt t\).
In (7) both positive singular tails up to \(e^{-t}\) have order \(t^{-1/2}\).

There is also a finitely generated torsion-free **solvable** group \(\Gamma\) on which (6) holds with the support of \(U\) generating \(\Gamma\), and for some \(c>0\)
\[
                 \sum_{g\in\Gamma}
                         |U(g)|\exp(\exp(c|g|_\Gamma))<\infty .       \tag{8}
\]
The two automorphisms still act by coordinate permutations.
Here \(|g|_\Gamma\) is ordinary word length for a finite generating set.
Thus even all exponential weights for the group word length are insufficient for excluding (6).
In (1) the length in the coefficient bound is intrinsic to the abelian lattice.

## Argument

### The endpoint with finite logarithms

Every nonzero member of \(\mathcal E_1\) on a torus has a finite logarithmic integral.
Indeed no point is flat by [C1393, quasianalyticity](Yin_C_A1393_v1.md#quasianalyticity-and-the-rank-calculation).
Near a zero take a real direction and a real or imaginary part with derivative of some order \(r\ge1\) bounded away from zero.
Such a direction exists by evaluating the first nonzero homogeneous Taylor polynomial.
In a small box use parallel intervals in this direction.
On each interval the set where that part has modulus at most \(s\) has length \(O(s^{1/r})\), uniformly.
In fact from a set of length \(L>0\) one can select \(r+1\) points spaced by at least \(L/(3r)\), successively discarding intervals of radius \(L/(3r)\).
The leading coefficient of their interpolating polynomial is \(O_r(s/L^r)\) by the Lagrange formula.
Repeated Rolle applied to the difference gives a point where the derivative of order \(r\) equals \(r!\) times that coefficient.
This proves the bound, and a finite cover followed by integration in logarithmic scale proves the assertion.
Nonzeros have zero sets of measure zero as well.

Every matrix over this ring on the lattice has its maximum pointwise rank almost everywhere by a nonzero minor of that size, unless the rank is zero.
The product of the positive singular values there dominates the absolute value of this minor by taking the corresponding exterior power.
This proves (2) at the base for bounded matrices before closure, by compactness for the upper logarithms.
Finitely many coefficients on a general \(A\) are all pulled back from a common lattice, preserving their joint laws by subgroup inclusion.

The classes of coefficients are closed under products, adjoints and conjugation by group letters by [C1393, derivatives and Fourier coefficients](Yin_C_A1393_v1.md#derivatives-and-fourier-coefficients).
In a step with infinite cyclic quotient and predecessor \(K\), a matrix over our bounded ring is supported on a finite interval of powers of the new letter with coefficients in \(B_1(K,A)\).
The interval matrices of [C509 (1)–(3)](Yin_C_A0509_v1.md#statement) have entries in that same ring over \(K\), including the conjugated coefficients.
By induction their ranks are integers and their omitted-zero logarithms finite.
Thus the increasing integer rank increments reach their bounded limit, giving integer rank and a finite lower logarithm by (3) there.
For a torsion-free abelian quotient use the preimage of the subgroup generated by the finitely many quotient labels and split this free abelian subgroup into cyclic steps.
Ranks and spectral measures do not change on passage back to the full group, by the right coset decomposition.
This proves the induction over the series.

For the closure use [the graph proof of C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
It applies with \(B_1(G,A)\) as the initial ring since it uses only the bounded initial entries, the adjoint operation and finite sums and products to encode graphs.
In detail, for a relative inverse on input \(x\) the new output \(y\) satisfies \(y=a^*w,\ a^*(ay-x)=0\), with an auxiliary column \(w\).
This gives a matrix \(D\) over the initial ring with input and output selections \(J_x,J_y\) on its kernel giving exactly the graph.
The rank of \(Z\) is the dimension of the output image, the nullity of \(D\) minus that of the stack of \(D,J_y\).
The two tail inequalities there bound the negative and positive logarithmic parts by the negative parts of the stacks of \(D\) with \(J_y,J_x\), respectively.
This proves (2).
For the scalar commutation use [C1328 (3)](Yin_C_A1328_v1.md#statement) with normalized matrix trace, which precludes even one finite absolute logarithmic integral for the pair.

### Nested sets for the shear

Use normalized Haar measure on \(\mathbb T^2\).
For \(N=1,2,4,\ldots\) we construct nested Borel sets \(E_N\) visited from every point by some iterate \(T^j\) with \(|j|\le 2N\).
Their neighborhoods of radius \(2r_N\), where \(r_N=N^{-20}\), have measure at most \(C/N\) in the maximum metric.

Start with \(E_1=\mathbb T^2\).
For \(N\ge2\) take the bad parameters
\[
           \min_{1\le j\le N}\|j\theta\|_{\mathbb T}\le 1/(2N^3).
\]
Their measure is at most \(1/N^2\) by the union bound.
Keep all of \(E_{N/2}\) at those parameters.
At the other parameters process the \(4N^3\) half-open intervals in the \(z\) coordinate of length \(1/(4N^3)\) in order.
Add each point in the current interval belonging to \(E_{N/2}\) unless an iterate of it with \(1\le |j|\le N\) was already added.
Two points related by such an iterate cannot be in the same interval.
Thus the first \(N+1\) nonnegative translates of the part added at the good parameters are disjoint, giving measure at most \(1/(N+1)\) for that part.
Every point in \(E_{N/2}\) is within \(N\) iterates in either direction of a point in \(E_N\).
The claimed visit bound follows by induction.

For the neighborhood estimate, the boundary at scale \(N\) lies on finitely many circles of the forms
\[
             \theta=\theta_0,\qquad z+j\theta=b/(4N^3)\pmod1,
                         \quad |j|\le C N^4,\quad b\in\mathbb Z .
\]
Indeed the parameter cuts at each scale \(M\le N\) use \(O(M^2)\) vertical circles and these are invariant under all translations in use.
The interval endpoints at earlier scales are also on the indicated grid.
At a single interval step a boundary slope index \(j\) can change by at most \(M\), since the operation uses the previously selected set, its translates and fixed cuts.
Boundaries of finite Boolean operations lie in the union of the boundaries of the inputs.
Summing at most \(4M^4\) over dyadic scales proves the slope bound.
There are \(O(N^7)\) circles, each with a \(2r_N\) neighborhood of measure \(O(N^4 r_N)\) by the defining linear forms.
This proves the neighborhood estimate including points of the closure.

Take a smooth probability density \(k\) supported on \([-1,1]^2\), specified below.
For \(N\ge2\) convolve the indicator of the open \(r_N\) neighborhood of \(E_N\) with the periodized density rescaled to radius \(r_N/4\), obtaining \(\psi_N\).
Set \(\psi_1=1\).
These functions lie in \([0,1]\), equal one on the \(r_N/2\) neighborhood and are supported in the \(2r_N\) neighborhood.
In particular \(\psi_N=1\) on the support of \(\psi_{2N}\).

### The two nonnegative logarithms

Write \(R_0 h=h\circ T^{-1}\) on a single copy.
Set
\[
 h_N=\sum_{j=1}^{4N+1}\prod_{i=0}^{j-1}(1-R_0^i\psi_N),
               \qquad F_N=1-(1-R_0)h_N .
\]
Every interval of \(4N+1\) consecutive iterates visits \(E_N\) by applying the visit bound at the middle point.
Thus the longest product vanishes, \(h_N=(1-\psi_N)(1+R_0h_N)\), and
\[
 F_N=\psi_N(1+R_0h_N),\quad
 \int F_N=1,\quad 0\le h_N\le4N,\quad
 0\le F_N\le 5N,\quad
 |\operatorname{supp}F_N|\le C/N .                                  \tag{9}
\]
In particular \(F_1=1\), and \(F_N\ge1\) on the support of \(F_{2N}\).

Use either of the increasing sequences
\[
         A_N=\exp\!\big(\exp((\log N)^2)\big)
                   \quad\text{or}\quad A_N=N .
\]
Both are at least \(N\).
In the rest of the proof \(A_N\) denotes a scalar.
Define
\[
 \begin{split}
 f_N(x,y)&=d F_{2N}(x)\big(20A_N+h_{2N}(y)-h_N(y)\big),\\
 g_N(x,y)&=d\big(20A_N+h_N(x)-h_{2N}(x)\big) F_N(y).
 \end{split}                                                        \tag{10}
\]
Each parenthesis is between \(12A_N\) and \(28A_N\).
The sums \(f=\sum_N f_N,\ g=\sum_N g_N\) over dyadic \(N\) are finite almost everywhere by (9), since the support measures are summable.
At exceptional points use \(e^{-\infty}=0\).
The identity
\[
 (1-R_y) f_N-(1-R_x)g_N
       = d\big(F_N(x) F_N(y)-F_{2N}(x) F_{2N}(y)\big)
\]
follows by expanding the two differences of \(h\) in terms of \(F\).
Hence \((1-R_y)f-(1-R_x)g=d\) almost everywhere.
Put \(a=e^{-f},\ b=e^{-g}\).
Then \(a R_x b=e^{-d} b R_y a\), giving (3) in the group von Neumann algebra itself by Fourier transformation of \(A\).
All functions are positive almost everywhere after exponentiation, hence give injective operators with dense range.
The logarithmic losses of \(P,Q,PQ\) have the laws of \(f,g,f+R_x g\), respectively, since right unitary factors preserve singular distributions.

### Distribution estimates

Each summand in (10) is bounded by \(C_d N A_N\).
The union of the supports at scales \(M\ge N\) has measure at most \(C/N\).
Also \(F_N\) exceeds \(cN\) on a set of measure at least \(c/N\) for some uniform \(c>0\).
Indeed the integral on the part below that level is at most \(Cc\) by (9), and the supremum is at most \(5N\).
Thus each of \(f,g\) exceeds \(c_d N A_N\) on a set of measure at least \(c_d/N\) after decreasing \(c_d>0\).

For \(A_N=N\) take the largest dyadic \(N\) at most a small constant times \(\sqrt t\).
The sum of earlier scales is at most \(C_d N^2<t\), proving the upper bound in (5).
A dyadic scale just above a sufficiently large constant times \(\sqrt t\) gives the lower bound.
For the first sequence put \(L=\exp(\sqrt{\log\log t})\) for large \(t\), so the formula at real \(L\) gives \(A_L=t\).
For the upper bound use \(L/4<N\le L/2\), since the sum of earlier scales is at most \(C_d L A_{L/2}=o(t)\).
Indeed \(\log A_{L/2}/\log t=\exp(-2\log 2\log L+(\log 2)^2)\to0\).
For the lower bound use \(L\le N<2L\), since \(c_d N A_N>t\) eventually.
This proves (4) and all three assertions on divergent logarithms.

### Smooth cutoffs at every strict relaxation of the threshold

The issue in differentiating the exponential of (10) is the very large height \(A_N\).
We give the required estimates with constants uniform in that height.
Use a probability density \(k\) proportional to \(\eta(s_1)\eta(s_2)\), where
\[
  \eta(s)=e^{-W(s)},\qquad W(s)=\exp(\exp((1-s^2)^{-1}))\quad(|s|<1),
                    \qquad\eta(s)=0\quad(|s|\ge1).
\]
We use the complex disk estimate of [C1393](Yin_C_A1393_v1.md#a-flat-function-and-the-two-square-roots) with a radius also depending on the derivative order.
For every \(\gamma>1\), real \(B\ge1\), and integer \(j\ge1\),
\[
 B|\eta^{(j)}(s)|
    \le (1+B\eta(s)) C_\gamma^j j!
                    \big(\ell(j)^\gamma+\ell(B)^\gamma\big)^j .      \tag{11}
\]

Here are details.
Put \(w=W(s)\), \(L(w)=\ell(w)\ell(\ell(w))^2\).
On a complex disk about \(s\) of radius \(c/L(w)\), \(W\) has modulus at most \(2w\) for sufficiently small absolute \(c>0\).
Indeed \(r=(1-s^2)^{-1}\ge1\), \(L(w)\) is comparable to \(e^r r^2\), and the change in \(r\) on the disk is at most \(C c e^{-r}\).
This bounds the change in \(e^r\) by \(C'c\).
On the smaller disk of radius \(c\min(1,j/w)/L(w)\) the same estimates with the extra radius factor give \(|W-w|\le C' c\,w\min(1,j/w)\le C' c j\), adjusting the constant.
The Cauchy estimate gives
\[
 |\eta^{(j)}(s)|\le e^{-w} C^j j!
                       \big((1+w/j)L(w)\big)^j .
\]
For each fixed \(j\) this tends to zero at either end, giving smoothness of the zero extension by successive differentiation.
When \(w\le2\ell(B)\), the last base \((1+w/j)L(w)\) is at most \(C_\gamma\ell(B)^\gamma\).
Otherwise \(B e^{-w}\le e^{-w/2}\).
Here \(e^{-w/(2j)}(1+w/j)L(w)\le C_\gamma\ell(j)^\gamma\), since \(L(w)\le C_\gamma\ell(w)^\gamma\), \(\ell(w)\le\ell(j)+\ell(w/j)\) and the exponential absorbs powers of \(w/j\).
This proves (11).

The same estimate holds for the two-variable density, up to \(C_\gamma^j\).
Indeed the argument just given uses \(w=W(s_1)+W(s_2)\) and the same smaller radius on each coordinate of a polydisk, which suffices since \(L\) is increasing.
The normalizing constant is fixed.
Thus for every mixed derivative of order \(j\ge1\) the scaled convolution satisfies
\[
 B|\partial^j\psi_N|
     \le (1+B\psi_N)\big(C_\gamma N^{20}\big)^j j!
                        \big(\ell(j)^\gamma+\ell(B)^\gamma\big)^j .   \tag{12}
\]
For the constant term on the right integrate just over the rescaled support box, using the inverse area from rescaling the density.
This costs only a constant.
Here and below superscript \(j\) on \(\partial\) denotes any ordered list of \(j\) coordinate differentiations.

### Differentiating the sums

In the products for \(h_N\), applying \(T^{-i}\) costs at most \((C N)^j\) in order \(j\).
There are at most \((5N)^j\) assignments of the differentiations to the factors in each product.
Use (12) with \(B=1\), bound undifferentiated factors by one and the product of factorials by \(j!\).
This gives, also for \(R_0 h_N\),
\[
          |\partial^j h_N|\le C N (C_\gamma N^{22})^j
                                         j!\ell(j)^{\gamma j}.
\]
It holds also for \(j=0\) by (9).
For (10) write each term as \(A_N\) times a cutoff, times \(1+R_0 h\), times the parenthesis divided by \(A_N\), with the constant \(d\).
Apply (12) with \(B=A_N\) on the cutoff.
The normalized parenthesis and its derivatives have the preceding bounds without the leading \(N\) factor, since \(A_N\ge N\).
The product rule, \(F_M\ge\psi_M\) and the lower bounds on the parentheses consequently give, for \(s_N=f_N\) or \(g_N\),
\[
 |\partial^j s_N|\le (1+s_N)
       \big(C_{\gamma,d} N^{23} (\ell(j)^\gamma+\ell(A_N)^\gamma)\big)^j j!
                    \qquad (j\ge1).
\]
The extra factor \(N\) allows the undifferentiated \(1+R_0h\) as well.
Write \(S_N=\sum_{M\le N}s_M\), with the same choice at every dyadic scale.
The same bound for \(S_N\) holds with \(N^{24}\) in place of \(N^{23}\), since \(\sum_{M\le N}(1+s_M)\le C N(1+S_N)\).

It follows that
\[
 |\partial^j e^{-S_N}|
     \le e^{-S_N/2} j!\big(C_{\gamma,d} N^{24}
                             (\ell(j)^\gamma+\ell(A_N)^\gamma)\big)^j .
                                                                    \tag{13}
\]
Indeed for \(j\ge1\) repeated differentiation gives one product per partition of the \(j\) positions into blocks, with a derivative of \(S_N\) on each block and sign \((-1)^p\) for \(p\) blocks.
This follows by adding each new position to an old block or starting a singleton.
For \(p\) blocks the sum of the products of block factorials is \(j!\binom{j-1}{p-1}/p!\), by ordering the blocks and counting ordered sizes.
The bound \(e^{-S_N/2}(1+S_N)^p\le C^p p!\) absorbs this denominator after dividing out the displayed exponential.
The resulting sum costs only a constant to the power \(j\).
Order zero is immediate.

For \(N\ge2\) take the difference \(e^{-S_N}-e^{-S_{N/2}}\).
Outside the support of \(s_N\) this vanishes on an open set.
On the support the previous cutoff equals one, so \(S_{N/2}\ge 12d A_{N/2}\) by (9)–(10).
Consequently both bounds (13) on this support hold with \(e^{-6d A_{N/2}}\) in place of the displayed exponential.
For either height sequence the differences sum absolutely in every derivative norm, giving smoothness of both coefficients with their stated pointwise values.
Integration by parts gives rapid coefficient decay for the second sequence.

For the first sequence fix \(\beta>1\) and take \(1<\gamma<\beta\).
For \(H=A_{N/2}\) one has
\[
 N^{24}\le C_{\beta,\gamma}\ell(H)^{\beta-\gamma},
 \qquad N^{24}\ell(A_N)^\gamma\le C_{\beta,\gamma}\ell(H)^\beta .
\]
Indeed \(\log\ell(H)=(\log(N/2))^2+O(1)\), with the corresponding formula for \(N\).
The base in (13) is therefore at most \(C(\ell(j)^\beta+\ell(H)^\beta)\), separating \(\ell(j)\ge\ell(H)\) and its opposite.
For \(j\ge1\),
\[
    e^{-3dH/j}(\ell(j)^\beta+\ell(H)^\beta)
                                      \le C_{d,\beta}\ell(j)^\beta
\]
by the same logarithm comparison as for (11).
Summing the remaining factors \(e^{-3dH}\), and including the first scale by (13), proves (1) for every \(\beta>1\).

### The periods and the two lengths

Use the tensor with rows
\[
                       (P,Q,1),\qquad (1,1,PQ)
\]
for \(U\).
The ratio has rows \(P,Q,(PQ)^{-1}\) and their inverses.
The product in reverse order in the first row is \((PQ)^{-1}QP=\lambda\) and in the second row it is \(PQ Q^{-1}P^{-1}=1\).
Each cyclic permutation gives the same scalar.
Thus [the six-position calculation of C1960](Yin_C_A1960_v1.md#constructing-the-periods-with-ordinary-fractions) gives (6) without any use of finite support.
Injectivity and contractivity follow from the corresponding facts at each position.
The coefficient conclusion follows by tensor products, multiplication and the lattice substitutions in (1).

In the second construction (5) gives \(J_t(P),J_t(Q)=O(\sqrt t)\) by integration.
The logarithmic losses of \(PQ\) and \(U\) are sums of the indicated nonnegative logarithms, using product measure for distinct factors.
Truncation is subadditive on these sums.
The column modulus squared dominates \(U^*U\), so its low tails are bounded by those for \(U\), by the dimension comparison of spectral subspaces.
For the matching lower bound use [C1987 (4)](Yin_C_A1987_v1.md#statement), applying since \(R^6=\mathrm{id}\) and \(U\) is bounded injective.
This proves (7).
For a decreasing tail \(p(t)=\tau\mathbf1_{(0,e^{-t})}(|C|)\) in (7), \(J_t(C)=\int_0^t p(s)\,ds\).
The upper bound follows from \(tp(t)\le J_t(C)\).
For a sufficiently large fixed \(L\) one has
\[
          (L-1)t p(t)\ge J_{Lt}(C)-J_t(C)\ge c\sqrt t .
\]
This gives the lower bound and also permits inclusion of the endpoint by monotonicity.

Finally replace \(G\) by
\[
               \widetilde G=\mathbb Z[1/2]^4\rtimes\mathbb Z^3
\]
where the additional generator acts by doubling, commuting with the two shears.
The inclusion of \(G\) is faithful, and the group is torsion-free and solvable by the two abelian groups in this extension.
The standard lattice generators and three quotient letters generate it by conjugation.
In \(\Gamma=\widetilde G^6\) every vector of \(A^6\) of maximum norm \(r\) has word length at most \(C\log(e+r)\).
Indeed expand the absolute coordinates in binary with their respective signs and use repeated doubling of the partial vector followed by addition of the next digit vector, at bounded extra length per digit.
The original \(U\) in the first construction has support in one coset of this lattice.
Thus (1) with \(\beta=2\) gives (8) for small \(c\), since \(\exp(c|g|_\Gamma)=O((e+r)^{1/2})\) there and each lattice shell has polynomial size.

To ensure generation by the support, denote the six doubling letters by \(t_i\).
Take the finite list of \(t_i\) and \(s t_i\), for each \(i\) and each standard lattice or shear generator \(s\) of its factor.
These letters generate \(\Gamma\).
Collect them in orbits under \(\alpha\).
Multiply \(U\) on the left by
\[
                   1+\sum_{\mathcal O} c_{\mathcal O}
                                      \sum_{g\in\mathcal O}g
\]
with small real coefficients making the perturbation have norm less than one.
This factor is invertible, is fixed by \(\alpha\) and preserves (6).
Fix a label \(h\) of the original support with nonzero coefficient.
Its projection to the six doubling coordinates is zero.
Thus its coefficient is unchanged, and for each listed \(g\) the coefficient at \(gh\) has nonzero linear coefficient at \(c_{\mathcal O(g)}\), since within one orbit the doubling coordinates are distinct.
Avoiding finitely many proper linear subspaces makes all these coefficients nonzero.
The new support therefore generates \(\Gamma\).
The bound (8) survives finite translation after decreasing \(c\), and a final nonzero scalar rescaling restores contractivity.
This proves the assertions without changing the trace or the periods.

## Current assessment

[Selected decision](#decision-reviewed-shear-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:04 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Endpoint theorem for finite shifts and their regular closure, two decay regimes of the scalar pair at the regular trace, periodic numerator with adjacent tails and length in the generated solvable group. |
| argument | [Argument](#argument) | Entire proof through (13) and both applications, including finite return sets, uniform derivative estimates at growing heights, trace distribution and support generation. |
| dependency | [C1393](Yin_C_A1393_v1.md#decision-reviewed-logarithmic-threshold) | The two equivalent Fourier definitions, stability, quasianalyticity at exponent one and the complex disk method at a flat point. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Finite interval rank increments and comparison after stabilization in each cyclic step, applied to bounded coefficient matrices. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph equations for relative inverses and both singular comparisons with the coordinate stacks for a bounded initial star ring. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Absolute logarithm comparison in the exclusion and the two-shift telescoping construction as a starting point. |
| dependency | [C1960](Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | Six-position tensor construction and its scalar products, with bounded coefficients substituted in the proof. |
| dependency | [C1987](Yin_C_A1987_v1.md#decision-reviewed-adjacent-columns) | Lower estimate (4) for a bounded injective numerator and its next translate. |

### Decision reviewed-shear-weights

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:09 |
| status | proved |
| reason | I accept the proof after R1961. The endpoint bound uses lattice length in the coefficient group, whereas (8) uses the length of the generated solvable group. Both weighted shift examples have infinite support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Endpoint theorem for finite shifts and their regular closure, two decay regimes of the scalar pair at the regular trace, periodic numerator with adjacent tails and length in the generated solvable group. |
| argument | [Argument](#argument) | Entire proof through (13) and both applications, including finite return sets, uniform derivative estimates at growing heights, trace distribution and support generation. |
| dependency | [C1393](Yin_C_A1393_v1.md#decision-reviewed-logarithmic-threshold) | The two equivalent Fourier definitions, stability, quasianalyticity at exponent one and the complex disk method at a flat point. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Finite interval rank increments and comparison after stabilization in each cyclic step, applied to bounded coefficient matrices. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Graph equations for relative inverses and both singular comparisons with the coordinate stacks for a bounded initial star ring. |
| dependency | [C1328](Yin_C_A1328_v1.md#decision-reviewed-complementary-losses) | Absolute logarithm comparison in the exclusion and the two-shift telescoping construction as a starting point. |
| dependency | [C1960](Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | Six-position tensor construction and its scalar products, with bounded coefficients substituted in the proof. |
| dependency | [C1987](Yin_C_A1987_v1.md#decision-reviewed-adjacent-columns) | Lower estimate (4) for a bounded injective numerator and its next translate. |
| review | [R1961](../audits/reviews/Yin_R_A1961_v1.md#finding) | Independent verification of the full endpoint argument and constructions including (1)–(13), both tails, regular trace and support generation. |
