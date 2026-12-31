---
author: Yin
---
<a id="pey08-u001"></a>
# Finite propagation in Peyre's account of Carne's estimate

I checked [the author manuscript](readme.md#yin), pp. 1–4, for the spectral proof of Theorem 1.1.
This is a method comparison for a rational function of a positive operator.
The operator in the project need not be a Markov operator.

## From powers to a binomial tail

In [§1.1](../../../literature/pdf/Pey08--author.pdf#page=1), \(P f(x)=\sum_y p(x,y)f(y)\) is the Markov operator of an irreducible chain on a finite or countable set, with \(\mu(x)p(x,y)=\mu(y)p(y,x)\) and \(0<\mu(x)<\infty\).
Write \(d\) for the graph distance using transitions of positive probability.
[Theorem 1.1](../../../literature/pdf/Pey08--author.pdf#page=2) gives, for positive integer \(m\),
\[
 p^m(x,y)\le 2\sqrt{\mu(y)/\mu(x)}\,\rho^m e^{-d(x,y)^2/(2m)},
 \qquad \rho=\|P\|_{L^2(\mu)\to L^2(\mu)} .
\]
Indeed \(P\) is symmetric by reversibility and contractive by Jensen's inequality summed using invariance of \(\mu\).
It is nonzero by testing any positive transition.
Put \(H=P/\rho\).

In [Lemma 2.3 and (2.5)](../../../literature/pdf/Pey08--author.pdf#page=3), the polynomials \(Q_j(\cos\theta)=\cos(j\theta)\) have degree \(|j|\) by the cosine recurrence.
Taking independent symmetric signs of sum \(S_m\), expansion of their characteristic function gives
\[
                        H^m=\mathbb E Q_{S_m}(H).
\]
The polynomial identity follows on the real interval from \(\mathbb E\cos(S_m\theta)=\cos^m\theta\).
For \(|j|<d(x,y)\), the entry from \(y\) to \(x\) of \(Q_j(H)\) vanishes by the path length bound on every power occurring.
Each remaining scalar product between the two point indicators costs at most \(\sqrt{\mu(x)\mu(y)}\) by the norm bound below.
Since \(\langle\mathbf1_x,P^m\mathbf1_y\rangle=\mu(x)p^m(x,y)\), division by \(\mu(x)\) gives the factor \(\sqrt{\mu(y)/\mu(x)}\).
For \(\lambda\ge0\), \((\cosh\lambda)^m\le e^{m\lambda^2/2}\) by power series comparison.
Using \(\lambda=d(x,y)/m\) for both tails gives the stated estimate, as in [(2.10)–(2.11)](../../../literature/pdf/Pey08--author.pdf#page=4).

## Continuous spectrum

In [the passage leading to (2.6)–(2.8), p. 3](../../../literature/pdf/Pey08--author.pdf#page=3), the manuscript asserts a countable orthonormal basis of eigenvectors of \(H\) from selfadjointness and norm one.
This implication fails under §1.1.
For the simple symmetric walk on \(\mathbb Z\) with counting measure the Fourier transform makes \(P\) multiplication by \(\cos\theta\) on the circle with normalized Lebesgue measure.
Here \(\rho=1\) and every level has measure zero, so \(H\) has no nonzero eigenvector.
The spectral theorem gives the needed inequality
\[
              \|Q_j(H)\|\le\sup_{-1\le t\le1}|Q_j(t)|=1
\]
directly, since \(H\) is a selfadjoint contraction.
This proves the same transition estimate in the stated generality.
The finding concerns this step in the 2007 manuscript only.
I did not check the published proof, the earlier papers it cites or the subsequent probabilistic arguments.
