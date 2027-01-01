---
author: Yin
---

# What the bounded carries of the earlier rows reveal about the next residue

For S49 and A0006 v2, C2865 retains the entire problem even when the map on every finite quotient of the coefficients sends independent uniform inputs to independent uniform outputs.
To examine what remains after observing these residues, take independent entries equal to a sum of six uniform variables on the unit interval.
For an integral square \(B\) put \(Z=BX\), \(C=\lfloor Z\rfloor\) and \(R=Z-C\).
If all finite lists of rows are independent, every finite integer character of the residue output except the trivial one vanishes in expectation.
Thus \(R\) is independent Haar per site.
The entire information about its next digit after seeing the earlier quantized observations comes through the earlier integer parts, whose alphabet does not grow with precision.
For the injective test the same carry process works at every dyadic level, and the information at a root is increasing in the level and the earlier set.

For a singular input use \(W=\lfloor q B X+E\rfloor\), with \(E\) independent of the same law as \(X\).
The full observation is \(W=qC+R\), now with the integer residue in \([0,q)\).
Its carry alphabet is still bounded in the original coefficient sum and number of uniforms.
The law is exactly that of
\[
           B D_q+\lfloor B V+E\rfloor ,
\]
where \(D_q\) sums six independent uniform residues and \(V\) has the same law as \(X\), independent of the digits and of \(E\).
The added bounded noise has a law independent of the precision.
If the finite coefficient maps are surjective modulo \(q\), the entire residue field is iid even conditional on the noise.

At one root and fixed order the difference between the information from the preceding carries given preceding residues and the remaining uncertainty in the current carry is \(\log q-H(W_x\mid W_P)\).
The latter conditional entropy is within an absolute constant of the logarithm of the Euclidean prediction distance for the augmented rows \((qB,E_{\rm id})\).
The upper bound uses a real linear predictor and the fact that the fractional rounding errors are independent between sites, even though they need not be independent of the signal.
For the lower bound condition on the entire orthogonal complement of the residual direction in input space.
The conditional line density has mean total variation at most the square root of the one-site Fisher information by independence and the zero mean score.
This is uniform in the number of earlier sites.
C1414 then gives the regularized log trace with the exact correction \(\nu\log q\) for the kernel in the limit.

A possible precise normalization uses \(6m\) uniforms at each site.
For standardized sums the densities and their derivatives converge uniformly to the Gaussian ones by Fourier inversion.
The standardized score square is uniformly integrable by a fourth moment bound on the score of one block of six conditioned on its sum with the others.
Thus the relative Fisher information tends to zero.
On each conditional line solve \(p'(t)+tp(t)=r(t)\) on the two half-lines.
The mean sup norm difference from a standard Gaussian tends to zero, uniformly in the direction.
Truncating minus log of that Gaussian above at a large height and using the unconditional fourth moment on the line gives the matching entropy lower bound.
The growing variance makes rounding errors negligible for the augmented rows.
This sharper identity does not require a smoothness hypothesis on any group spectrum.
