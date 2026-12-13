---
author: Yin
---

# Integral graded Betti limits and nonintegral generic rank in five variables

## Statement

The [ordinary polynomial matrix lemma](Yin_C_A0426_v1.md#a-rank-lemma-for-ordinary-polynomial-matrices) proves integrality through four variables.
We give counterexamples in higher dimensions and isolate additional conditions that hold in the [twisted polynomial models](Yin_C_A0426_v1.md#the-polynomial-ring).

### Counterexamples

For every \(r\ge5\), every \(m\ge1\) and every sequence of fields \(k_i\), there exist \(N_i\rightarrow\infty\) and symmetric \(N_i\)-by-\(N_i\) matrices \(X_i\) of homogeneous forms of degree \(m\) over \(R_i=k_i[z_1,\ldots,z_r]\) with the following properties.
Put \(C_i=\operatorname{coker}(X_i\colon R_i(-m)^{N_i}\rightarrow R_i^{N_i})\).
For each fixed pair \((j,n)\), the graded Betti number \(\beta_{j,n}(C_i)/N_i\) is eventually constant with an integer value.
Here \(\beta_{j,n}\) counts summands \(R_i(-n)\) in homological degree \(j\) in a minimal graded free resolution.
The ranks of multiplication on each fixed degree, divided by \(N_i\), also stabilize at integers.
Nevertheless,
\[
                 0<\lim_i\frac{\operatorname{rank}_{k_i(z)} X_i}{N_i}<1.
\]
Thus the dimension cutoff in the ordinary lemma is sharp even if both the matrix and its transpose must satisfy the graded tests.
This does not settle the twisted polynomial assertion in higher dimensions, as [a further test](#a-further-test-in-the-twisted-models) will show.

In the twisted models, dimensions of the spans of all degree \(t\) multiples of the kernel at each fixed input degree \(p\) also have integral normalized limits, as in (1) below.
The counterexamples just stated fail (1).
For \(r\ge7\), all sufficiently large fixed \(m\) and any sequence of fields, there are further counterexamples satisfying (1) whose kernels have \(N_i\) minimal generators, all linear.
At \(r=7\) these fail (1) applied to the matrix of kernel generators, which the twisted models would also have to satisfy.

### Positive tests

Under the hypotheses of the ordinary rank lemma, now allowing any \(r\), if the normalized graded Betti numbers in columns one through \(k\) vanish in the limit at each fixed degree above some bound as in (2), the generic rank limit is integral for \(r\le2k+2\).
In particular, for five and six variables one may take \(k=2\).
With (1), a counterexample there must have positive integer limits for the normalized counts of new kernel generators in arbitrarily high degrees.

In five variables, even without (1), a nonintegral generic rank limit forces (3) for each of the four columns from two through five.
Equivalently, in each column the positive degrees \(e_l\) of strictly positive normalized limsup are infinite in number and have square summable relative gaps \((e_{l+1}-e_l)/e_l\).
In particular \(\log e_l=o(\sqrt l)\).
No group counterexample follows from the numerical constructions.

## Argument

### Pure resolutions and symmetric matrices

First take \(r=5\), \(m=1\) and write \(S=k[z_1,\ldots,z_5]\).
For a strictly increasing degree sequence \(d=(0,1,d_2,d_3,d_4,d_5)\), use [Eisenbud and Schreyer, Theorem 5.1, p. 875](https://www.ams.org/journals/jams/2009-22-03/S0894-0347-08-00620-6/S0894-0347-08-00620-6.pdf#page=17), also [arXiv:0712.1843v3, Theorem 5.1, p. 24](../literature/pdf/ES09--arxiv-v3.pdf#page=24).
It supplies a nonzero finite length graded module with a pure minimal free resolution over \(S\) for any \(k\).
Its free term in homological degree \(j\) consists of \(u b_j(d)\) copies of \(S(-d_j)\), where \(u>0\) is the minimal number of generators and \(b_0=1\).
Dividing the Herzog–Kühl formula on [journal p. 860](https://www.ams.org/journals/jams/2009-22-03/S0894-0347-08-00620-6/S0894-0347-08-00620-6.pdf#page=2) by the entry in column zero gives
\[
 b_j(d)=\prod_{\substack{1\le l\le5\\l\ne j}}
                  \frac{d_l}{|d_l-d_j|}\qquad (1\le j\le5).
\]
In particular \(v=u b_1>u\) is the number of linear relations.
The first differential \(M\colon S(-1)^v\rightarrow S^u\) has generic rank \(u\), since its finite length cokernel vanishes over the fraction field.
Consequently \(M^{\mathsf t}\colon S(-1)^u\rightarrow S^v\) is injective, first over the fraction field and hence over \(S\).
The symmetric matrix
\[
              P_d=\begin{pmatrix}0&M\\ M^{\mathsf t}&0\end{pmatrix}
\]
has size \(u(1+b_1)\) and generic rank \(2u\).
Its cokernel is the direct sum of the two cokernels.
The transpose contributes only in homological degrees zero and one, since its one-step presentation is injective and minimal.
Thus in homological degrees zero and one the respective nonzero entries are both \(u(1+b_1)\), at internal degrees zero and one.
In each column \(2\le j\le5\) the only nonzero entry is \(u b_j\) at \(d_j\).

### Choosing the multiplicities

Set \(a_0=10000\).
For every \(a\ge a_0\) in increasing order and, within each \(a\), for \(q=5,4,3,2\) in this order, use the degree sequence \(d(a,q)\) given by
\[
         d_0=0,\qquad d_1=1,\qquad
         d_j=a+j-2+\mathbf 1_{\{j>q\}}\quad (2\le j\le5).
\]
Give each of these sequences a positive rational weight \(x_{a,q}\).
A weight \(x\) on a sequence contributes \(x b_j\) at \((j,d_j)\) for \(j\ge2\).
At step \((a,q)\), let \(c\) be the total contribution of all earlier steps at \((q,a+q-2)\).
Choose
\[
                   x_{a,q}=\frac{\lfloor c\rfloor+1-c}{b_q(d(a,q))}.
\]
This makes the entry a positive integer.
At this same \(a\), all later values of \(q\) shift the degree in that column up by one, and all later values of \(a\) give strictly larger degrees there as well.
Hence the entry remains unchanged.
Every possibly nonzero entry in columns two through five is settled this way, as column \(j\) starts at degree \(a_0+j-2\).

Since \(a\le d_j\le a+4\) for \(2\le j\le5\), the formula for \(b_j\) gives
\[
          1<b_1\le16,\qquad b_q\ge \frac{a^3}{4^3(a+3)}\ge\frac{a^2}{128}.
\]
Indeed the factor from \(d_1=1\) in \(b_q\) is \(1/(d_q-1)\) and the other three denominators are at most four.
It follows that
\[
         \sum_{a,q} (1+b_1(d(a,q))) x_{a,q}
          \le 4\cdot17\cdot128\sum_{a\ge a_0}a^{-2}
          \le\frac{8704}{a_0-1}<1.
\]
The rapid growth of each selected \(b_q\) makes it possible to correct every entry at this small total cost.

For \(i\ge1\), keep the finitely many steps with \(a\le a_0+i-1\).
Choose the above modules over \(k_i\), writing \(u_{i,a,q}\) for the corresponding numbers of generators.
Take \(N_i\ge i\) clearing the denominators of all \(x_{a,q}/u_{i,a,q}\) in this truncation.
Use \(N_i x_{a,q}/u_{i,a,q}\) copies of \(P_{d(a,q)}\) and fill the remaining diagonal positions up to size \(N_i\) with scalar blocks \((z_1)\).
The displayed bound leaves room for this, and the number of scalar blocks is an integer since all the other block sizes and multiplicities are integers.

The resulting \(X_i\) is symmetric.
The scalar blocks contribute no entries in homological degrees \(j\ge2\), and \(\beta_{0,0}(C_i)=\beta_{1,1}(C_i)=N_i\).
Thus the normalized graded Betti numbers stabilize as asserted.
For every fixed \(n\), the normalized Hilbert function is the finite sum
\[
      \frac{\dim_{k_i}(C_i)_n}{N_i}
       =\sum_{j=0}^5(-1)^j\sum_{b=0}^n
          \frac{\beta_{j,b}(C_i)}{N_i}\,h_{n-b},\qquad h_t=\binom{t+4}{4}\quad(t\ge0),
\]
by exactness in degree \(n\).
Subtracting from \(h_n\) proves the multiplication rank assertion.
On the other hand, the generic rank deficiency divided by \(N_i\) is
\[
        \sum_{a\le a_0+i-1,\ q} (b_1(d(a,q))-1)x_{a,q}.
\]
It tends to a strictly positive number less than one by positivity and the same bound on the total size.

For arbitrary \(r\ge5\) and \(m\ge1\), send each of the five original variables \(z_l\) to \(z_l^m\) in \(R_i\).
This makes \(R_i\) free over the original ring, with basis the monomials whose first five exponents lie between zero and \(m-1\) and whose remaining exponents are arbitrary.
Consequently the resolutions stay exact after extension of scalars.
Multiplying all shifts by \(m\) makes the resulting differentials homogeneous of degree zero, and their entries still have zero constant term, so the resolutions are minimal.
The same finite Hilbert function calculation now uses \(h_t=\binom{t+r-1}{r-1}\).
Generic ranks are unchanged because the substitution is injective on the polynomial ring and preserves the vanishing and nonvanishing of every minor.

### A further test in the twisted models

For a degree \(m\) matrix \(X_i\) of size \(N_i\) write
\[
 K_i(p)=\ker\big(X_i\colon (R_i)_p^{N_i}\rightarrow(R_i)_{p+m}^{N_i}\big)
 \qquad(p\ge0).
\]
Here \(p\) is the degree of the input polynomial, without the shift by \(m\).
For \(p,t\ge0\), consider the \(k_i\)-span \((R_i)_t K_i(p)\) of the products of these kernel vectors with scalar forms of degree \(t\).

Assume the setup of [the rank quotient and the one-block construction](Yin_C_A0426_v1.md#adjoining-one-polynomial-block), allowing any fixed number \(r\) of new variables.
In particular assume a division ring \(T\) in the coefficient rank quotient, with convergence of normalized ranks of every fixed rectangular matrix over \(T\) to its \(T\)-rank.
Absorb the previous field variables into \(k_i\).
Take the finite models of a homogeneous expression \(X\) with coefficients on the right in \(T\).
The only parts needed from that construction are (7)–(9) through the assertion that conjugating each degree map gives a matrix over \(T\) in the quotient.
They follow from the substitutions and the extension under inversion in any fixed dimension, before the ordinary rank lemma is used.
Then
\[
               \lim_i\frac{\dim_{k_i}\big((R_i)_t K_i(p)\big)}{N_i}
                     \in\mathbb Z\qquad\text{for all fixed }p,t.
               \tag{1}
\]

Indeed, denote the matrix over \(T\) in (9) at input degree \(p\) by \(F_p\).
Let \(B\in M_{h_p,\ell}(T)\) consist of a right \(T\)-basis of its kernel, with \(h_p=\binom{p+r-1}{r-1}\).
Lift the columns of \(B\) to homogeneous expressions \(Y_1,\ldots,Y_\ell\) of degree \(p\) by using their entries as the right monomial coefficients, in the same order as in (9).
Choose finite representatives of these coefficients and the corresponding models \(Y_{i,l}\).
Let \(L_i\subset (R_i)_p^{N_i}\) be the image on constant inputs of the block row of the \(Y_{i,l}\).
After the degree \(p\) basis change \(U_{i,p}\), the matrix giving this image represents \(B\) by (9) at input degree zero.
Thus \(\dim L_i=\ell N_i+o(N_i)\).
The dimension of \(K_i(p)\) is also \(\ell N_i+o(N_i)\) by the rank computation for \(F_p\).
Since \(F_p B=0\), the rank of \(X_i\) on \(L_i\) is \(o(N_i)\).
Here the output basis change for the row of the \(Y_{i,l}\) cancels the input basis change for \(X_i\) in their composition.
It follows that \(L_i\cap K_i(p)\) has codimension \(o(N_i)\) in both spaces.
If \(\ell=0\), one uses \(L_i=0\).

Taking all degree \(t\) multiples of the intersection gives a common subspace of the two spans of multiples.
Its codimension in each span is bounded by \(h_t\) times the corresponding original codimension, by multiplying a vector space complement by the \(h_t\) monomials.
Thus the two dimensions differ by \(o(N_i)\) for fixed \(t\).
The span \((R_i)_t L_i\) is exactly the image on input degree \(t\) of the row of the \(Y_{i,l}\), since the ordinary field variables commute with the matrix entries.
Applying (9) to the row gives a fixed rectangular matrix over \(T\), proving (1).

### Failure for the constructed matrices

Take first \(r=5,m=1\) and \(p=a_0-1\).
The scalar blocks and the maps \(M^{\mathsf t}\) are injective.
For each block \(M\), its kernel in \(S(-1)^v\) is generated entirely in internal degree \(d_2=a\) by the pure resolution.
Thus \(K_i(p)\) comes just from \(a=a_0\), and its degree \(t\) multiples give the entire kernel on these first blocks in input degree \(p+t\).
For a first block its kernel dimension there is
\[
                v h_{p+t}-u h_{p+t+1}+\dim_{k_i}(\operatorname{coker}M)_{p+t+1}.
\]
After division by \(u\) the last term depends only on the degree sequence and \(t\), by the normalized Betti formula.
It is eventually zero because the module has finite length.
There are just four degree sequences at \(a=a_0\).
For all sufficiently large \(t\) the normalized dimensions in (1) therefore equal the polynomial
\[
             \sum_{q=2}^5 x_{a_0,q}
                      \big(b_1(d(a_0,q)) h_{p+t}-h_{p+t+1}\big).
\]
Its fourth forward difference is \(\sum_q x_{a_0,q}(b_1(d(a_0,q))-1)\), strictly between zero and one.
If the values at all large integers were integral, that difference would be integral too.
Hence at least one fixed \(t\) violates (1).

The same argument applies after extension of scalars with \(p=m(a_0-1)\).
The first blocks still have their kernels generated in that single input degree.
The cokernel Hilbert function divided by \(u\) is eventually polynomial of degree less than \(r-1\), or zero.
Indeed the original finite length graded vector space tensored with the free monomial basis above gives a finite list of shifts, with multiplicities divided by \(u\) independent of \(i\), of the ring on the last \(r-5\) variables.
For \(r=5\) these contributions vanish at large degrees.
For \(r>5\) they have eventual degree at most \(r-6\).
Replacing \(p+t+1\) by \(p+t+m\) and taking the \((r-1)\)-st difference now gives the same nonintegral value.

Consequently this counterexample rules out the use of fixed graded Betti limits alone in [the twisted polynomial argument](Yin_C_A0426_v1.md#adjoining-one-polynomial-block).
It does not refute that argument with additional hypotheses such as (1), or provide a torsion-free group example for [strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract) or [zero divisors](../tasks/Yin_T_A0002_v1.md#contract).

### A counterexample with all kernels generated by linear vectors

Even (1) together with integral graded Betti limits and symmetry does not suffice in arbitrary dimension.
We give an example with seven variables and all sufficiently large fixed \(m\).
Its kernels have \(N_i\) minimal generators, all of input degree one.
This leaves open the effect of (1) in five and six variables without a bound on the degrees of the kernel generators.

Use the same symmetric blocks, now with pure sequences of length seven over \(k_i[z_1,\ldots,z_7]\).
The existence theorem and the formula for \(b_j\) apply with seven positive degrees and \(d_1=m\).
We also allow the shorter list \((0,m,m+1)\), using the two-variable finite length module and then extending by the remaining five variables.
Extension preserves generic rank and the minimal resolution by freeness.
For either kind of list the symmetric block again has size \(u(1+b_1)\), generic rank \(2u\), and entries \(u b_j\) in the indicated degrees for \(j\ge2\).

Let \(m\ge5\).
For \(a\ge 2m\) in increasing order and \(q=7,6,5,4,3\) in descending order use
\[
  d_0=0,\quad d_1=m,\quad d_2=m+1,\qquad
  d_j=a+j-3+\mathbf 1_{\{j>q\}}\quad(3\le j\le7).
\]
In computing the weights, start with a contribution \(3/(4b_2)\) to the weight of the very first list \(d(2m,7)\).
This contributes \(3/4\) to \((2,m+1)\).
Then at each step, including that first step, add \((\lfloor c\rfloor+1-c)/b_q\) to the weight, where \(c\) is the accumulated entry at \((q,a+q-3)\) just before this addition.
As above, these entries are thereby made positive integers and never change again.
All weights at individual steps are rational.

Over these lists, \(b_1,b_2=O(m)\) uniformly since
\[
      b_1=(m+1)\prod_{j=3}^7\frac{d_j}{d_j-m},\qquad
      b_2=m\prod_{j=3}^7\frac{d_j}{d_j-m-1},
\]
and the individual ratios are at most three.
Also \(b_q\ge(m/(2a))^2(a/5)^4\), using the factors from \(m,m+1\) and the four other large degrees.
Thus all additions after the initial contribution have total weight \(O(m^{-3})\) by summing \(O(m^{-2}a^{-2})\) over \(a\ge2m\).
Their total contribution to the column two entry and to the normalized size is \(O(m^{-2})\).

At each finite truncation by \(a\), including at least \(a=2m\), let \(s\) be the column two entry so far and write \(x_{a,q}\) for the full weight of each long list.
Then \(s=3/4+O(m^{-2})<1\) for large \(m\), uniformly in the truncation.
Add the short list with weight \((1-s)/m\).
Indeed \(b_1=m+1\), \(b_2=m\) for this list, so the normalized entry \((2,m+1)\) becomes exactly one.

To check the total size, observe that on the first list the product telescopes to give
\[
 \frac{b_1}{b_2}=\frac{m+1}{m}\frac{m-1}{m+4},\qquad
 \frac{1}{b_2}=\frac{1}{32m}+O(m^{-2}).
\]
Thus the normalized size cost per unit of column two is \(1-127/(32m)+O(m^{-2})\) for that list and \(1+2/m\) for the short list.
Including all corrections, the total normalized size is
\[
     \frac34\left(1-\frac{127}{32m}\right)
                 +\frac14\left(1+\frac2m\right)+O(m^{-2})
          = 1-\frac{317}{128m}+O(m^{-2})<1
\]
for all sufficiently large \(m\), uniformly in the truncation.
Fix such an \(m\).
As above, clear denominators at truncation \(a\le2m+i-1\) to obtain the requisite multiplicities, taking \(N_i\ge i\), and complete to size \(N_i\) with scalar blocks \((z_1^m)\).
The normalized generic deficiency, the sum of weight times \(b_1-1\) including the short list, has a limit because the contributions from the long lists are summable and the short weight converges.
It is positive by the first list and bounded strictly below one by the uniform bound on the size.
All normalized graded Betti entries stabilize at integers as before, including the entry in column two fixed at one.
All normalized multiplication ranks therefore do as well.

Every kernel is generated in input degree \(d_2-d_1=1\), by exactness of the resolutions and injectivity of the transpose and scalar blocks.
Hence \(K_i(0)=0\), and for all \(p\ge1\) we have \((R_i)_t K_i(p)=K_i(p+t)\).
This proves (1) for the example.
All assertions persist with extra variables by extension of scalars.

### Iterating the kernel test

The seven-variable example fails the next application of (1).
Choose an \(N_i\)-by-\(N_i\) matrix \(Y_i\) whose columns form a \(k_i\)-basis of \(K_i(1)\).
Any two choices differ by an invertible constant change of columns and have the same dimensions of all spans in (1) for \(Y_i\).
We may take the second differentials of the chosen pure resolutions, with zero rows inserted in the other summands.
Their columns have degree one and are a basis in that degree by minimality and exactness.
On each long list the kernel of this second differential is generated in input degree \(d_3-d_2=a-m-1\).
The short list has injective second differential.

Set \(p=m-1\).
Only the first group \(a=2m\) contributes to the kernel of \(Y_i\) in that input degree, and multiplication by all forms of degree \(t\) recovers the full kernel of this group at \(p+t\).
By the remaining free resolution on each of those blocks, the normalized dimensions of the spans in (1) for \(Y_i\) are eventually polynomial in \(t\).
Their sixth forward difference is
\[
             \sum_{q=3}^7 x_{2m,q}\big(b_2(d(2m,q))-b_1(d(2m,q))+1\big).
\]
Indeed each shifted free summand contributes one to this difference before normalization, and the alternating sum from the third differential onward is the generic kernel dimension of the second differential.
Equivalently the first differential has generic rank \(u\), so the second has generic rank \(u(b_1-1)\) by exactness.
The displayed number is positive since \(b_2>b_1\) on the first list by the telescoping ratio, and all other contributions are nonnegative.
It is less than one since \(b_1>1\) and the entire normalized entry in column two is one.
This contradicts integrality of all the span dimensions after normalization in the limit.

In a twisted model with \(\dim K_i(1)=N_i\), the construction proving (1) yields a single degree one expression with finite models \(\widetilde Y_i\) whose column spaces \(L_i\) agree with \(K_i(1)\) up to codimensions \(o(N_i)\).
Choose preimages under \(\widetilde Y_i\) of a basis of \(L_i\cap K_i(1)\) and complete them to a basis of its constant input space.
On these preimages keep the same map, and on the remaining vectors choose images completing the intersection basis to a basis of \(K_i(1)\).
This gives a matrix \(Y_i\) of the stated kind differing from \(\widetilde Y_i\) on constant inputs by rank \(o(N_i)\).
On any fixed input degree \(p\) the rank of the difference is at most \(h_p\) times this error by taking monomial multiples.
The two degree \(p\) kernels thus have intersection of codimension \(o(N_i)\) in both, by restricting the difference to either kernel.
Taking all degree \(t\) multiples preserves this estimate up to the factor \(h_t\), so (1) for \(\widetilde Y_i\) also holds for \(Y_i\).
Hence the seven-variable example cannot be realized by these twisted models either.

### A sufficient bound on the degrees of the first syzygies

Return to arbitrary \(A,B,m\) as in [the ordinary rank lemma](Yin_C_A0426_v1.md#a-rank-lemma-for-ordinary-polynomial-matrices), with any \(r\ge1\) and the same assumption on the limits of multiplication ranks.
Let \(1\le k\le r\).
Suppose there is a fixed \(D\ge m\) such that, for each fixed \(b>D\) and \(1\le j\le k\),
\[
                         \beta_{j,b}(C_i)/N_i\longrightarrow0.
                         \tag{2}
\]
Here \(C_i\) is the cokernel for the given rectangular matrix.
Then the generic rank limit is integral whenever \(r\le2k+2\).
In particular, for five and six variables it suffices to control the degrees of the minimal generators of the kernel, with \(k=2\).
The seven-variable example has exactly this bound with \(D=m+1\).

Use [the decomposition and compactness argument](Yin_C_A0426_v1.md#pure-diagrams-and-escaping-degrees) in dimension \(r\).
That argument, up to its formula (2), has no four-variable restriction.
For the resulting measure on lists \(d=(0,m,\ldots,d_s)\) and the free list, each finite \(d_j\) with \(1\le j\le k\) is at most \(D\) almost surely.
Indeed at any fixed \(b>D\) the mass of the lists with \(d_j=b\) tends to zero by (2) and positivity, since \(b_j(d)\) has a positive lower bound there.
All previous factors in its product are bounded below by \(1/b\), and all later factors are at least one.
The condition \(d_j=b\) depends on only finitely many prefixes, so it has zero limiting mass.
Take the countable union over such \(b,j\).

As in that argument put \(F_d(n)=\sum_{d_j\le n}(-1)^j b_j(d)\).
For every nonfree list in this support and \(M\ge0\) we claim
\[
                \sum_{n=0}^M |F_d(n)|\le C_{D,r}(M+1).
\]
The complete sum vanishes after the last degree.
In any partial sum the terms with \(d_i\le D\) are bounded by \((D+1)^r\), since a factor with a larger degree is at most \(1+d_i\) and a factor with a smaller degree is at most \(d_i\).
It remains to consider an interval \(d_j\le n<d_{j+1}\) with \(d_j\le M\) and terms \(i\le j\) with \(d_i>D\).
Write \(g=d_{j+1}-d_j\).
For such a term the first \(k\) positive degrees contribute at most \(C_{D,k}(1+d_i)^{-k}\) to \(b_i(d)\), since \(d_l/(d_i-d_l)\le D(D+2)/(1+d_i)\) for \(l\le k\).
The factor indexed by \(j+1\) is at most \(1+d_i/g\).
The other \(s-k-2\) factors are each at most \(1+d_i\).
Therefore
\[
         b_i(d)\le C_{D,k}(1+d_i)^{s-2k-2}(1+d_i/g)
                   \le C_{D,k}(1+M/g).
\]
Summing over at most \(\min(g,M+1)\) positions and over at most \(r\) intervals proves the claim.
The [averaging and summation argument](Yin_C_A0426_v1.md#the-four-variable-estimate) now applies unchanged, since it uses exactly this bound and eventual vanishing on each nonfree list.
It gives integrality of the generic rank limit.

For a rectangular matrix use the same test (1) with input and output multiplicities \(B N_i\) and \(A N_i\) in the definition of \(K_i(p)\).
If (1) is imposed and \(r\in\{5,6\}\), a failure of integrality must therefore have strictly positive normalized limits of new kernel generators in arbitrarily high degrees.
Indeed in input degree \(p\ge1\) their number is
\[
                 \dim K_i(p)-\dim\big((R_i)_1K_i(p-1)\big).
\]
In each such degree its normalized limit is an integer by the two rank tests.
Constant kernel vectors only give redundant columns of the original presentation, which can be split off by a constant change of basis and contribute no new generators at \(p\ge1\).
Thus the displayed count equals \(\beta_{2,p+m}(C_i)\).
If all sufficiently high limits vanished, (2) would apply.

### A restriction on gaps between degrees in five variables

Assume only the hypotheses of the ordinary rank lemma except that \(r=5\).
For \(j=2,3,4,5\) put
\[
           E_j=\{0\}\cup\{b\ge1:\limsup_i\beta_{j,b}(C_i)/N_i>0\}.
\]
If the generic rank limit is nonintegral, then for every such \(j\),
\[
                \sum_{n\ge1}
                     \frac{1+\operatorname{dist}(n,E_j)}{(n+1)^2}
                 <\infty .
                 \tag{3}
\]
In particular, under (1), the degrees where the normalized number of new kernel generators has a positive limit must satisfy this restriction after adding the shift \(m\).

Use again the measure \(\mu\) from [the pure diagram argument](Yin_C_A0426_v1.md#pure-diagrams-and-escaping-degrees).
For almost every list, each finite positive \(d_j\) belongs to \(E_j\) for \(2\le j\le s\), by the same prefix argument as for (2).
Put \(w=\mu(\{(0)\})\).
For \(r=5\), even without knowing integrality, \(w\) is the limiting generic rank deficiency \(A-\alpha\) of [the ordinary rank lemma](Yin_C_A0426_v1.md#from-generic-rank-to-the-hilbert-function).
To see this, for each list write
\[
                  H_d(n)=\sum_{d_j\le n}(-1)^j b_j(d) h_{n-d_j}.
\]
We have \(H(n)=\int H_d(n)\,d\mu(d)\) by summing the differences in the pure diagram argument.
For a list of length \(s\ge1\), the realization theorem above in \(s\) variables and extension to five show that \(0\le H_d(n)\le h_n\), since the Hilbert function is divided by the number of degree zero generators.
For each such list \(H_d(n)/h_n\rightarrow0\) by the complete alternating sum.
For the free list this ratio is one.
Bounded convergence proves the assertion about \(w\).

Fix \(j\in\{2,3,4,5\}\), and write \(\delta(n)=1+\operatorname{dist}(n,E_j)\).
For a nonfree list satisfying the support condition above we claim the uniform estimate
\[
          \sum_{n\ge 2m}\frac{\delta(n)}{(n+1)^2}|F_d(n)|\le C_m.
          \tag{4}
\]
For \(z=n+1/2+\mathrm i y\), set
\[
          Q_d(z)=\frac{\prod_{l=1}^s d_l}{\prod_{l=0}^s(z-d_l)}.
\]
The partial fraction coefficient at \(d_l\) is \((-1)^{s-l}b_l\).
Direct integration gives
\[
           F_d(n)=\frac{(-1)^s}{2\pi}\int_{\mathbb R}
                         Q_d(n+1/2+\mathrm i y)\,dy .
\]
Indeed the symmetric integral of \(1/(c+\mathrm i y)\) is \(\pi\operatorname{sign}(c)\) for real \(c\ne0\), and the complete alternating sum is zero.
The integral of \(Q_d\) itself is absolutely convergent since \(s\ge1\).

Write \(N=n+1\) and \(L_l=1+|n-d_l|+|y|\).
For \(n\ge2m\) the factors at \(0,m\), including the numerator \(m\), give a bound \(C_m/(N+|y|)^2\).
Every other factor satisfies
\[
                    \frac{d_l}{|z-d_l|}\le C(1+N/L_l),
\]
since \(|z-d_l|\) is comparable to \(L_l\) for integer \(d_l\).
For \(|y|\ge N\) all these other factors are bounded and \(\delta(n)\le N\).
Integrating the absolute value with weight \(\delta(n)/N^2\) over this part gives \(O_m(N^{-2})\).

For \(|y|\le N\) and \(j\le s\), one has \(\delta(n)\le L_j\), so the factor at \(d_j\) together with \(\delta(n)\) is at most \(C N\).
If \(j>s\), use \(\delta(n)\le N\) by itself.
In either case at most three other factors remain.
Using the arithmetic mean bound on the product of three nonnegative numbers by the mean of their cubes, inserting ones as necessary, gives
\[
      \frac{\delta(n)}{N^2}|Q_d(n+1/2+\mathrm i y)|
           \le C_m\left(N^{-3}+\sum_{l=2}^s L_l^{-3}\right).
\]
The first term integrates over \(|y|\le N\) to \(2N^{-2}\).
Each \(L_l^{-3}\) integrates over the whole line to \((1+|n-d_l|)^{-2}\), whose sum over \(n\) is bounded independently of \(d_l\).
This proves (4).

The fourth backward difference \(\Delta^4 H(n)\) is an integer and equals \(w+\int_{d\ne(0)}F_d(n)\,d\mu(d)\).
If \(w\) is nonintegral, then \(|\Delta^4 H(n)-w|\ge\operatorname{dist}(w,\mathbb Z)>0\).
Applying (4) to the integral and summing first over finite ranges proves (3).

In particular \(E_j\) is infinite, since a finite set would give a divergent harmonic tail in (3).
Write its positive elements in increasing order as \(e_l\).
Then (3) implies
\[
                    \sum_l\left(\frac{e_{l+1}-e_l}{e_l}\right)^2<\infty .
\]
Indeed on \([e_l,e_{l+1})\) the sum of \(\delta(n)\) is at least a constant times \((e_{l+1}-e_l)^2\), by summing the distances to the nearer endpoint and adding one at each integer.
Thus the squared relative gaps with denominator \(e_{l+1}\) are summable.
The ratios \(e_l/e_{l+1}\) consequently tend to one, so one can use \(e_l\) as denominator as well.
Conversely the upper bound by a constant times the squared gap on each interval shows that this summability implies (3).
In particular \(\log e_l=o(\sqrt l)\), by bounding the logarithmic increments by the relative gaps and applying Cauchy–Schwarz to an arbitrary tail of the square summable sequence.

### Sources and scope

The search of 13 December 2026 concerned integrality of normalized Hilbert and Betti limits and the realization of prescribed pure degree sequences.
The [existing positive decomposition](Yin_C_A0426_v1.md#pure-diagrams-and-escaping-degrees) and its [independent source check](../audits/reviews/Yin_R_A0368_v1.md#sources-and-limits-of-inspection) supply the compactness argument for arbitrary fields.
For the counterexamples one needs the converse construction of actual modules.
A search on pure free resolutions over arbitrary fields located [Eisenbud and Schreyer](https://doi.org/10.1090/S0894-0347-08-00620-6).
The research delegate for Yin checked the journal conventions and Herzog–Kühl formula on pp. 859–860, Theorem 5.1 on p. 875 and the construction in its proof on pp. 877–878, as well as the [preprint](../literature/pdf/ES09--arxiv-v3.pdf#page=1) on pp. 1–2 and 24.
We use the pure resolution existence theorem and the numerical formula for the indicated strictly increasing degree sequences, over arbitrary fields, without an independent review of their proofs.
No assertion about a particular primitive integral multiple on a pure ray is needed.
Further searches on graded Betti limits and submodules generated by low degree syzygies did not supply the stated rank criterion or counterexamples in the inspected results.
The realization theorem suffices for the constructions above.
A local request for the journal PDF returned HTTP 403, so the local edition is the indicated arXiv v3.
Whether all the iterated constraints from the twisted multiplication maps force integrality in higher dimensions remains unresolved here.

## Assessment history

### Decision graded-rank-tests

| Field | Value |
| --- | --- |
| date | 2026-12-13T03:39 |
| status | open |
| reason | Both counterexamples, the comparison with the twisted models and the bounds on Betti degrees await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes of counterexamples over arbitrary sequences of fields, the extra twisted tests, the degree bound and the necessary distribution of degrees in dimension five. |
| argument | [Proof](#argument) | Whole proof, including the exact multiplicities, both kernel tests, all limits, the estimates (2)–(4) and the scope of each conclusion. |
| dependency | [Rank models and compactness](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | The finite rank quotient and (7)–(9) before any dimension restriction enters, plus (1)–(2) and the averaging argument for pure diagrams. |
| dependency | [Positive pure decomposition](../literature/pdf/BS12--arxiv-v1.pdf#page=10) | Boij and Söderberg, §2 and Theorem 2, arbitrary fields, as used in C426. |
| dependency | [Pure resolutions](../literature/pdf/ES09--arxiv-v3.pdf#page=24) | Eisenbud and Schreyer, Theorem 5.1 and the Herzog–Kühl formula, arXiv v3 pp. 1–2 and 24, journal pp. 859–860 and 875, arbitrary fields and degree sequences. |

### Decision reviewed-graded-rank-tests

| Field | Value |
| --- | --- |
| date | 2026-12-13T03:45 |
| status | proved |
| reason | The independent review verifies both families of counterexamples, the two additional tests, the degree threshold and the estimates on gaps. The preprint formula is on page 3 after the conventions on page 2. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both classes of counterexamples over arbitrary sequences of fields, the extra twisted tests, the degree bound and the necessary distribution of degrees in dimension five. |
| argument | [Proof](#argument) | Whole proof, including the exact multiplicities, both kernel tests, all limits, the estimates (2)–(4) and the scope of each conclusion. |
| dependency | [Rank models and compactness](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | The finite rank quotient and (7)–(9) before any dimension restriction enters, plus (1)–(2) and the averaging argument for pure diagrams. |
| dependency | [Positive pure decomposition](../literature/pdf/BS12--arxiv-v1.pdf#page=10) | Boij and Söderberg, §2 and Theorem 2, arbitrary fields, as used in C426. |
| dependency | [Pure resolutions](../literature/pdf/ES09--arxiv-v3.pdf#page=24) | Eisenbud and Schreyer, Theorem 5.1 and the Herzog–Kühl formula, arXiv v3 pp. 2–3 and 24, journal pp. 859–860 and 875, arbitrary fields and degree sequences. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0372_v1.md#graded-rank-tests) | All assertions, all proof branches, limits, and the precise pages and scope of the source inputs. |

## Current assessment

[Selected decision](#decision-reviewed-graded-rank-tests)
