---
author: Yin
---

# Splitting the filtration of a rationally triangularized cyclic cokernel

For A0006 v2 on S49, the rank loss of D384 leaves the excess rank in off-diagonal couplings.
Write \(R=\mathbb QG\) and work on right modules presented by left multiplication on columns.
The cokernel of any stable input of C2814 over \(R\) is a direct sum of permutation modules \(\mathbb Q[Z_i\backslash G]\) for the embedded cyclic groups of the central elements, with the appropriate multiplicities.
Indeed the scalar pivots, weights, shifts and common multiplier are all units over the rational group ring, leaving just the differences.
The inverse of any injective upper triangular presentation equivalent to this input has every diagonal block inverse a finite sum of rational group terms and fractions \(a(1-z_i)^{-1}b\).
For a diagonal block \(D\), send a column \(v\) to \(D^{-1}v\) modulo finite rational group columns in the affiliated algebra.
This embeds its right cokernel.
Restrict to the finite list of cyclic directions on the left of the fractions.
For each commensurability class there is one common finite-index cyclic subgroup of these directions.
Use one denominator for that class by geometric sums.
By C2797 the resulting class vanishes exactly when its numerator vanishes on the right cosets of this subgroup, independently across the classes.
This embeds the cokernel into a finite sum of the same kind of permutation modules.

Choose one cyclic subgroup for each orbit of commensurability classes under conjugation by \(G\).
After transporting the directions by conjugation and passing to finite-index subgroups, every module needed is a summand of finite sums of the permutation modules for these representatives.
Homomorphisms between them use only the corresponding commensurator.
Suppose finite subsets of that commensurator together with the cyclic generator lie in a subgroup \(K\) normalizing a common power \(Z_p\), with \(K/Z_p\) of finite rational cohomological dimension.
We may pass to a smaller power to fit all the finite directions and finite supports before choosing this \(K\).
Work with the maps among permutation modules in their common bases over \(\mathbb Q[K/Z_p]\) and extend scalars to \(R\).
The matrices, images and kernels so obtained are induced from the corresponding maps and modules over \(K\).

## Detecting the final diagonal cokernel

The surjection from the cokernel of the triangular presentation onto the cokernel of the last diagonal block composes with the embedding above.
Its image is therefore induced from a sum of images \(M\) of matrices over \(S=\mathbb Q[K/Z_p]\).
Each is a direct summand upon restriction to \(\mathbb QK\), so has projective dimension at most one over that ring by the injective square presentation of the diagonal cokernel.
Over \(S\) each has finite projective dimension by tensoring a finite length resolution of the trivial module over the field with this module.
A regular normal element \(d=1-z^p\) cuts out \(S\).
Present \(M\) over \(\mathbb QK\) by a free cover \(F\) with projective kernel \(P\).
Since \(F d\subseteq P\), reduction gives an exact sequence
\[
           0\longrightarrow M^\sigma\longrightarrow P/Pd
            \longrightarrow F/Fd\longrightarrow M\longrightarrow0 .
\]
The kernel \(Fd/Pd\) at the left is a twist of \(F/P\) by conjugation with \(d\), hence has the same projective dimension.
The finite dimension therefore has to be zero by shifting twice.
The last diagonal cokernel is thus induced from projective \(S\)-modules, and the surjection splits because all the maps before induction are surjections onto those images.
Induct on the earlier blocks since their total cokernel is now a summand of the original permutation modules.
Thus \(\sigma=0\) in the sense of D384, forcing the modular losses on the diagonal blocks.
In particular for the original group \(H\), the quotient \(H/Z\) has finite rational cohomological dimension by C787 and the finite-dimensional contractible cover, also for the free product with the tree generators.
This rules out arbitrary triangular splittings in the original group with bounded diagonal coefficient sums and only the specified zero-drop auxiliaries.
