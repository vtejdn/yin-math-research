---
author: Yin
---

# Replacing the interval bit only on its small singular spaces

On 30 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) I tested the construction in [C2571](../claims/Yin_C_A2571_v1.md#one-interval-system) on the specific spaces used to prove (7) there.
The point is to avoid an intertwining condition on all the other inputs.
This is a test of a direct replacement at the interval layer.
The other measured bits may keep their exact values in this test.

## Setup

Use \(B,a,b_i,u,A,D,M_j=A+a^j D a^{-j}\) of C2571 (5), and \(\Lambda=\mathbb Z\wr\mathbb Z\) with shift \(t\), and put \(M=B\times\Lambda\).
Write \(s\) for the bit of the origin lamp and \(s_l=t^{-l}s t^l\).
For \(j\ge1\) set
\[
           E_j=(1-s_{-1})s_0\cdots s_{j-1}(1-s_j).
\]
Its trace is \(2^{-j-2}\).
Work in \(\Gamma=(B*\langle r\rangle)\times\Lambda\) with \(r\) a fresh infinite-order letter.
Multiply the open propagation terms in (6) on the left by \(r\), leaving the closed terms unchanged.
This is an output unitary change since \(r\) commutes with the lamp.
No change is made to the original small spaces.
Test a replacement of \(s\) by any scalar \(F\) of total absolute coefficient sum at most \(m\) over the integral group ring of **any** overgroup of \(\Gamma\).
Do not assume it commutes with \(r\) or any other letter.
The same reasoning applies if different tests use different \(F\)'s.

Use an input with right endpoint column \(x\) over the group
\(B_j=\langle u,a^j b_i a^{-j}:1\le i\le l\rangle\);
this contains the spectral projections of \(|M_j|\).
In matrix notation on this column, with \(E_j\) on the right, the interval lift is
\[
       \xi=\sum_{l=0}^j t^l a^{l-j} x E_j,\qquad
       \eta=\sum_{l=0}^j t^l a^l D a^{-j}x E_j.
\]
Use any nonzero square integrable column, or matrices of columns with the summed trace.
With the original measured marker \(s\) only the right boundary output \(t^j M_j x E_j\) remains.
The first row after substitution is
\[
     F r C+(1-F) Z,\qquad
     C=(t^{-1}-a)\xi,\qquad Z=A\xi+\eta .
\]
Here \(C=t^{-1}a^{-j}x E_j-t^j a x E_j\).
The trace norm of the lift in the Hilbert space of columns is bounded by
\(\sqrt{(j+1)(1+\|D\|^2)}\|x\|_2\sqrt{\tau E_j}\).

## A uniform lower estimate on the earlier positions

At the left endpoint the coefficient of \(Z\) is \((A+D)a^{-j}x\).
Every entry of \(a^{-j}x a^j\) is supported on \(\langle a^{-j}u a^j,b_i\rangle\).
This subgroup has trivial intersection with \(\langle u\rangle\).
Indeed if \(u^n\) lies there for \(n\ne0\), then \(a^j u^n a^{-j}\) belongs to the HNN side of the amalgam, impossible by normal form.
The power \(a^j\) is outside the edge group by the exponent map, and \(u^n\) is outside by killing the base.
Thus powers of \(u\) applied on the left give mutually orthogonal translates of that space.

In (5) linearize each occurrence of a group mark or spectral bit in the affine measured system by a separate word circuit.
Each such word contains \(u^{\pm1}\) or \(p(u)\).
Indeed the ordinary mark uses \((qz)z^{-1}\) written as a product of two conjugates using \(u,u^{-1}\), and the bit input uses a conjugate of \(p(u)\).
All other letters in this linearization at distance zero are \(b_i^{\pm1}\).
On the indicated subgroup an equation \(w-u^{\pm1}v\) has squared norm \(\|w\|^2+\|v\|^2\).
For \(w-p(u)v\) it is \(\|w-v/2\|^2+\|v\|^2/4\) by the same orthogonality and the half trace.
All other word equations have unitary factors.
Thus the norm of the residual controls every word input and intermediate output with a constant depending only on the fixed formulas.
What remains of the original coordinates is controlled by a finite scalar matrix.
Indeed the scalar residuals with word outputs set to zero together with the list of word inputs have trivial joint kernel, since a common kernel vector would extend with zero intermediate outputs to a kernel vector of \(M_0\).
The fixed scalar matrix therefore has positive least singular value.
Consequently \(\|(A+D)a^{-j}x\|_2\ge c\|x\|_2\) uniformly.

## Separation by the fresh letter

The output coefficients of \(C\) and separately of \(Z\) at different powers \(t^l\) are orthogonal on the \(B\) side.
Use the exponent of \(a\), zero on \(B_j\), \(A\) and \(D\).
In \(Z\) it is \(l-j\).
The boundary coefficients in \(C\) have distinct exponents as well.
Hence a nonzero \(W\in\mathbb Z\Lambda\) with coefficient sum at most \(m\) satisfies
\[
       \min(\|W C\|_2,\|W Z\|_2)\ge c_m\|x\|_2\sqrt{\tau E_j}.
\]
It suffices to bound \(\|W t^l E_j\|_2\) below by \(c'_m\sqrt{\tau E_j}\) for each relevant position.
Write the finite sum \(W t^l\) as powers of \(t\) times lamp polynomials on the right.
The distinct powers give orthogonal terms.
Each nonzero polynomial has at most \(m\) frequencies.
Choose at most \(m-1\) coordinates which separate these frequencies, adding one coordinate at each step that splits an existing class.
Conditioning on \(E_j\) leaves independent uniform arcs or full circles.
Use the uniform arc lower bound in C2573 on these coordinates successively, keeping the others fixed.
The sum of squared coefficients is at least one, independent of the phases at the other sites.

Finally group the terms of \(F\) by cosets \(h\Lambda\), with nonzero coefficients \(W_h\in\mathbb Z\Lambda\).
Use the graph with these edges joining \(hM\) to \(hrM\).
It is a finite forest by free product normal form after quotienting by the common lamps in each coset of \(\Gamma\).
A nonbacktracking circuit would give a word in the free letter \(r\) with intervening letters of \(B\), reduced at every change of sign, lying in \(B\).
There is a leaf different from \(M\) if any edge occurs.
On that coset the output is a single translate of \(-W_h Z\) or \(W_h C\), since \(W_h\) commutes with \(r\).
If there are no edges the output is \(Z\).
This proves a lower bound of order \((1+j)^{-1/2}\) relative to the norm of the lift, even though its measured relative error is exponentially small in \(P_j\).
Thus the direct replacement cannot work on the displayed spaces, even if the labels of \(F\) change at each scale.
It does not cover changes to the lift, replacements after the single-modulus linearization or all subspaces of the von Neumann module generated by these columns.

## The original equations without a free auxiliary letter

It is possible to remove the auxiliary \(r\) altogether.
The following is stronger on the actual small spaces of (7) of C2571 and gives the next test on S49.
Assume \(\|M_j x\|_2\le\epsilon\|x\|_2\) for sufficiently small fixed \(\epsilon>0\).
For \(F\ne1\) integral of bounded total coefficient sum the original first output \(F C+(1-F)Z\) has norm bounded below by a positive constant times the lift norm, uniformly for large \(j\).
Only \(F=1\) permits decay of the relative error, of order \((1+j)^{-1/2}\).

At \(M_j\) every original mark is computed separately with unitary letters and at least one unitary \(u\) or \(u^{-1}\) or the spectral bit \(p(u)\).
The triangular equations and the scalar injectivity argument above imply that some input \(v\) to such a gate has norm at least \(c\|x\|_2\).
Indeed if all these inputs are small the outputs are also small by the residual bound, and propagation forward and backward through the other unitary letters forces every operand, auxiliary and final word value to be small.
The constant scalar matrix controls the rest.
For the chosen output \(w\) the corresponding \(Z\) coordinate at \(l\) is
\[
           (a^{l-j}w-\kappa(u)a^{l-j}v)t^l E_j,
        \qquad \kappa(u)=u^{\pm1}\text{ or }p(u).
\]
Here \(v,w\) are the original entries of \(x\), and \(\|w-\kappa(u)v\|_2\le\epsilon\|x\|_2\).
In the unitary case \(w\) is large as well.

The groups \(a^d B_j a^{-d}\) have pairwise trivial intersection for distinct integers \(d\).
Indeed if \(y\in B_j\) and \(a^q y a^{-q}\in B_j\), \(q\ne0\), normal form forces both elements into the amalgamating subgroup.
Its intersection with \(B_j\) is precisely the free subgroup on \(t_{ji}\) for the chosen \(j\), by the retraction killing the original HNN base.
Conjugation by \(a^q\) moves that list of free letters to height \(j+q\) in the free group component, giving trivial intersection.
Likewise the elements \(u_d=a^d u a^{-d}\) freely generate by reduced words across the amalgam.

Put \(W=1-F\ne0\), with coefficient sum at most \(m+1\).
Project the output \(W Z+F C\) to a coset of \(M\) supporting at least one term of \(W\), then translate back to \(M\).
Write the terms of this part of \(W\) as
\[
        c_i h_i a^{d_i}\ \otimes\ f_i t^{q_i},
\]
with a nonzero integer \(c_i\), a zero-height letter \(h_i\) of \(B\), and a lamp monomial \(f_i\).
Take the joint output degrees \((y,j+c+y)\) in \(a,t\).
This picks out precisely those terms with
\[
                 q_i-d_i=c,\qquad d_i-j\le y\le d_i,
\]
at \(l=j+y-d_i\).
Fix one term and its \(c\), varying \(y\) on its interval.
Drop the endpoints \(y=d_i\) of every term and the at most \(2m\) heights where the translated \(F C\) occurs.
This leaves \(j-O_m(1)\) choices.
At each such \(y\), remove the common power of \(t\) on the right, with the lamp projection translated accordingly.
For our gate the coefficient is
\[
       \sum_i c_i f_i
            (h_i a^y w-h_i\kappa(u_{d_i})a^y v).
\]
The conditional arc estimate permits retaining any one group of equal \(f_i\), in particular the one containing the chosen term, with a fixed factor times \(\sqrt{\tau E_j}\) in norm.
Within this group the pairs \((h_i,d_i)\) are distinct.

First regard the last display for this group as a formal tensor
\[
    \sum_i c_i\big(\delta_{h_i}\otimes w
                          -h_i\kappa(u_{d_i})\otimes v\big)
           \ \in\ \ell^2(B)\otimes\ell^2(B_j).
\]
For \(\kappa(u)=u^{\pm1}\) the edges \(h_i,h_i u_{d_i}^{\pm1}\) are distinct in a forest since the \(u_d\) form a free family.
A leaf gives norm at least \(\min(\|v\|_2,\|w\|_2)\).
For \(\kappa=p\), group the lines \(h_i\langle u_{d_i}\rangle\) which are equal.
Different lines meet in at most one point since the cyclic groups have trivial intersection.
Choose one line and omit all intersections and all \(h_i\), at most twice the number of terms.
What remains on it has norm at least \(c_m\|v\|_2\).
Indeed the Fourier series is \(P p\) with \(P\) a sparse nonzero integral Laurent polynomial.
Its distance from any polynomial \(Q\) supported on the omitted points is bounded below.
On the positive and negative cosine arcs the differences are \(P-Q\) and \(-Q\).
Apply the sparse arc estimate to both and use \(\|P\|_2\ge1\).

For polynomial \(\kappa\) the formal tensor norm is the actual norm after translating each basis vector \(b\) to the coset \(b a^y B_j\), except at boundedly many \(y\).
Indeed every pair of distinct labels can collide for at most one \(y\) by pairwise trivial intersection.
The list from all terms before choosing \(y\) suffices.
For \(p\) first truncate its Fourier series at a large order depending only on \(m\) and the desired small error.
This has arbitrarily small error in the tensor norm and also after translation, because \(u_{d_i}^n a^y B_j\) are distinct over \(n\) for \(y\ne d_i\) by the earlier normal form test for powers of \(u\).
Use the triangle inequality before and after the truncation.
Thus \(j-O_m(1)\) orthogonal output degrees all give the same fixed lower estimate.
This proves the assertion.

## Arbitrary complex coefficients and a left fraction

For the specific lift used in C2571, start with \(y_0\) in the small space of \(Y_j\) over \(G_j\) and use the exact word-graph lift \(x\) to \(M_j\).
This gives a stronger estimate for arbitrary sparse scalar multipliers, with no condition on their coefficients.
Write \(C\) and \(Z\) as above without a free auxiliary letter.
For any two scalar group polynomials \(P,Q\) in any overgroup supported on at most \(m\) elements each,
\[
 \|PC+QZ\|_2\ge c_m(\|P\|_2+\sqrt{j+1}\|Q\|_2)\|x\|_2\sqrt{\tau E_j}.
\]
The term with \(Q\) is the interior argument above, choosing its largest coefficient in modulus.
The comparison for the unitary gate now uses the whole finite forest.
Once a leaf edge is bounded by the norm of the formal tensor divided by the smaller of the two vector norms, delete that edge and subtract its contribution.
At most \(m\) iterations give a uniform bound for all coefficients, even with complex phases.
For the bit case use the line containing the largest coefficient.

To bound \(P C\), note that \(x\) includes an operand \(v_0\) over \(G_j\) of norm at least \(c\|x\|_2\) and a copy \(t_{ji}^{-1}v_0\) for the corresponding first stable letter.
Use one separate word circuit for each original group or bit occurrence, with a copy of that operand in the input list.
The bound follows from the same scalar injectivity argument.
The group on \(G_j,t_{ji}\) is their free product.
Indeed start with just this stable letter and eliminate \(u\) by its one HNN relation, since \(h_{ji}\) does not involve \(u\).
All later embeddings are injective.
Hence for every scalar group polynomial \(R\) on \(B\) with at most \(m\) modes,
\[
                \|R x\|_2\ge c_m\|R\|_2\|x\|_2 .
\]
Use the two columns \(R v_0\), \(R t_{ji}^{-1}v_0\).
The edges between \(hG_j\) and \(h t_{ji}^{-1}G_j\) for distinct \(h\) in the support form a forest by the free product decomposition.
A leaf in either output isolates its coefficient.
Peel leaves as before.

Decompose \(P\) first over cosets of \(M\), then by powers of the lamp shift.
For a single power the norm at either end of \(C\) is bounded below by the same estimate, using the sparse lamp inequality and applying the preceding bound after the appropriate right translation by \(a^{-j}\) or \(a\).
It is bounded above by \(\sqrt m\) times the corresponding product of norms by the triangle inequality.
Each height has two endpoints at distance \(j+1\).
Their output levels form a forest of finite paths with at most \(m\) edges.
Peeling the paths gives the lower bound for \(PC\).
Now use the bound for \(Q\) and \(\|QZ\|_2\le C_m\sqrt{j+1}\|Q\|_2\|x\|_2\sqrt{\tau E_j}\) to bound \(PC\) by a constant times \(\|PC+QZ\|_2\).

In particular a replacement of \(s\) by a left fraction \(L^{-1}N\) with two scalar group polynomials of bounded support size and \(L\) injective leaves an error at least \(c_m/\sqrt{j+1}\) relative to the lift, by multiplying on the left by \(L\) and taking \(P=N,Q=L-N\).
Use \(\|L\|\le\sqrt m\|L\|_2\).
This argument also bounds the error after perturbing the input and auxiliary values with relative norm \(o(1/\sqrt{j+1})\), since after clearing \(L\) the resulting coefficients have operator norm at most a constant times \(\|P\|_2+\|Q\|_2\).
The order is sharp using the open equation alone.
