---
author: Yin
---

# Do local tensor prices see the ratio of the two integer Gram determinants?

For A0006 v2 on S49, compare the ordinary matrix calculation in OpenAI, The arithmetic tensor curve I, Section 3, with C1203.
The matrix formula uses only elementary divisors.
This test does not use any of the asserted existence or extension theorems for prices.

On a frame of C1203 (1), use diagonal matrices with entries \(d_i,e_i\) respectively, each repeated \(d_i\) times.
Both have size \(nc\).
For a diagonal positive integer matrix \(M\), use \(L_{p,M}(u)=\log(\operatorname{size}(M)^{-1}\sum_j M_{jj,p}^u)\), where the subscript \(p\) means the absolute value with \(|p|_p=p^{-1}\).
The right derivative of \(L_{p,P}-L_{p,Q}\), summed over the primes and multiplied by \(n/2\), gives the frame value.
The analogous assertion for the block frames uses a direct sum over blocks and the elementary divisors in each block.
This gives a direct application of the matrix expression but requires a slope estimate at zero.

For a positive integral square \(B\) on an infinite group one can retain the infimum while making the unscaled differences uniformly small over *all* positive parameters in the sum of the suprema at the primes.
The elementary divisors can be taken from actual primitive integral columns.
For a first step replace each pair by \(K(v_i,w_i)\) plus either sign of \((e_j g,0)\), for every \(j\), with disjoint support after each of the required operations.
The two signs cancel all cross terms in the group-ring frame.
As \(K\) grows the frame value tends to the given one, and every new input has a unit entry.
If desired use the same reasoning with unscaled shifted copies to insert any desired number of prescribed coefficients.
For a finite group one may pass first to the direct product with an infinite cyclic group, preserving the regular law.
Add a fixed small part of two coordinate frames with \(w=0\) and \(w=e_j g\) supported separately from \(v=e_j\).
Their output norms squared are \(1+K_j\) and \(1+2K_j\) where \(K_j=\|B e_j\|_2^2\), using selfadjointness.
The first norm squared is one on the input side in both frames.
The two consecutive multiples plus one are coprime.
Repeating the original list first makes this addition arbitrarily cheap.
For each prime the resulting list has a positive fraction of pairs in which both numbers are units.

For each pair \(i\) use \(N_i=(d_i e_i)^b\) copies on disjoint translates by right multiplication.
Use all the sign choices, with identical signs across both columns in the pair.
The new squared norms are \(N_i d_i,N_i e_i\).
Repeat each collection enough times to make \(N_i 2^{N_i}\) times its multiplicity independent of \(i\).
The full group-ring frame is then multiplied by one integer.
All input columns still have a coefficient \(1\) or \(-1\), and the weights \(d_i/(nc)\) summed by type are exactly preserved.
For a fixed prime the two new valuations are
\(b(a_i+b_i)+a_i\) and \(b(a_i+b_i)+b_i\) with \(a_i=v_p(d_i)\), \(b_i=v_p(e_i)\).
Their difference did not change.
At every threshold up to \(b\) the rank losses agree.
At every nonnegative parameter the absolute difference of the two exponentials is at most \(1/(eb)\), by \(s e^{-bs}\le1/(eb)\) with \(s=u(a_i+b_i)\log p\).
The fixed positive common unit fraction gives the same estimate up to that reciprocal on the log scale.
The set of primes involved is fixed for this last step.
The two local logarithms therefore converge to each other even in the sum of uniform norms.
One can also make their derivatives uniformly close away from zero.
Their difference of slopes at zero needs no limiting calculation and stays exactly the original value up to the factor \(n/2\).

An outstanding issue is whether an a priori restriction to well-chosen frames avoids this distortion.
The example concerns unrestricted literal integral frame tests.
It can use exponentially many sign choices, though a Walsh matrix with at most \(2N_i\) rows suffices.
