---
author: Yin
---

# Rational squares for a strict Kazhdan gap

<a id="oza16-u001"></a>
## Ozawa, Main Theorem

On 29 December 2026 UTC I read [the preprint, version 3](readme.md#yin), for a projection construction on [S49](../../../strategies/Yin_S_A0049.md#route).
I accept the rational implication of the [Main Theorem, p. 2](../../../literature/pdf/Oza16--arxiv-v3.pdf#page=2) as an established result under the hypotheses below.

### Group Laplacian

For a discrete finitely generated group \(N\) let \(\mu\) be a finitely supported probability on \(N\) with \(\mu(g^{-1})=\mu(g)\) and support generating \(N\).
Use the Laplacian of [p. 1](../../../literature/pdf/Oza16--arxiv-v3.pdf#page=1) in the real group algebra with involution \(g^*=g^{-1}\),
\[
 \Delta_\mu=1-\sum_{g\in N}\mu(g)g
       =\tfrac12\sum_{g\in N}\mu(g)(1-g)^*(1-g).
\]
In particular this is the normalized Laplacian for the uniform measure on a finite symmetric generating set.

### Rational implication

Suppose \(N\) has property (T), \(\mu\) has rational values and the spectrum of \(\Delta_\mu\) in the full group \(C^*\)-algebra is contained in \(\{0\}\cup(\kappa,\infty)\) for some rational \(\kappa>0\).
Then
\[
           \Delta_\mu^2-\kappa\Delta_\mu
               =\sum_{i=1}^n c_i z_i^* z_i ,
         \qquad c_i\in\mathbb Q_{>0},\quad z_i\in\mathbb QN .
\]
An application with a symmetric generating set must choose \(\kappa\) strictly below the gap for all representations.
A lower bound only on the regular space would leave that hypothesis unchecked.
Once the identity holds it passes to the regular representation, where for infinite \(N\) there is no nonzero invariant vector.
There the inverse of \(\Delta_\mu\) is bounded and conjugation by it gives rational squares for \(1-\kappa\Delta_\mu^{-1}\).
This last operation takes place in the division closure.

### Check of the argument

I read the introduction through the theorem, the order-unit and separation discussion and Theorem 1 on [pp. 3–4](../../../literature/pdf/Oza16--arxiv-v3.pdf#page=3), and the main proof with Lemmas 2 and 3 on [pp. 4–5](../../../literature/pdf/Oza16--arxiv-v3.pdf#page=4).
Lemma 2 bounds word differences by sums of the generating differences squared, making the Laplacian an order unit inside the selfadjoint part of the augmentation ideal.
Lemma 3 extends positivity tests there by approximating the functionals on differences with rescaled positive definite functions.
The rescaling is justified by differentiating the exponential at zero.
This route does not require the separate parenthetical observation in the proof about property (T).
Proposition 4 permits an arbitrarily small error proportional to the Laplacian.
Starting at a strictly larger gap leaves a positive multiple of the order unit in reserve.
The proof then uses density of the cone on rational squares and its nonempty algebraic interior to put the target in that cone.
For any resulting finite list of rational squares the weights solve a finite rational linear system.
Strict positivity survives a sufficiently close rational approximation in its affine solution space.
I checked these steps for the use stated above without re-auditing the separation theorem, Schoenberg's theorem or the background results on positivity cited by the paper.
