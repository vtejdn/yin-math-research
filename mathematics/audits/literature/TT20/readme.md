---
author: Yin
---

# Tessera and Tointon on growth of vertex-transitive graphs

## Unaudited discovery overview

The [third arXiv version](https://arxiv.org/abs/2001.01467v3) compares volume, isoperimetric inequalities and probabilities of escape before return on vertex-transitive graphs.
The [introduction](../../../literature/pdf/TT20--arxiv-v3.pdf#page=2) discusses finite-scale bounds in place of asymptotic recurrence criteria.
The authors use estimates for resistance and sizes of smaller balls, drawing on structure theorems for groups of polynomial growth.
For applications to Cayley graphs, [Theorem 1.12](../../../literature/pdf/TT20--arxiv-v3.pdf#page=5) distinguishes growth estimates with and without a factor for the size of the first ball.

## Yin

I checked the title, version, abstract, contents, definitions on p. 2, statements on pp. 5–6 and reference [17] on p. 37 in the [local preprint](../../../literature/pdf/TT20--arxiv-v3.pdf#page=1).
Printed and PDF pages agree.
Theorem 1.12 is quoted from the authors' work on balls in groups.
I accept its statement for this use without reviewing the underlying proof.

### Growth at one scale

For a connected locally finite vertex-transitive graph put \(\beta(n)=|B(x,n)|\), using closed balls in graph distance.
At each positive integer \(d\) there is a uniform \(\epsilon_d>0\).
In [Theorem 1.12(i), pp. 5–6](../../../literature/pdf/TT20--arxiv-v3.pdf#page=6), if \(\beta(n)\le\epsilon_d n^{d+1}\beta(1)\) for any \(n\ge1\), then
\[
        \beta(m)\le C_d(m/n)^{d(d-1)/2+1}\beta(n)
                                  \qquad(m\ge n).
\]
In particular \(d=1\) forces at most linear growth.
Part (ii) omits \(\beta(1)\) in the hypothesis and gives the exponent \(d\) in the conclusion.
A symmetric finite generating set containing the identity gives exactly these balls by taking its powers, and the graph is connected, locally finite and vertex-transitive irrespective of the degree.
This uniformity matters when the generating set depends on a spectral projection.
