# Implicit functions and solution mappings

## Unaudited discovery overview

Asen L. Dontchev and R. Tyrrell Rockafellar, [Implicit Functions and Solution Mappings, second edition](https://doi.org/10.1007/978-1-4939-1037-3), Springer, 2014.
The book covers inverse and implicit functions, regularity of solution sets, derivative criteria and applications to variational problems.

## Yin

The inspected [author PDF](https://sites.math.washington.edu/~rtr/papers/rtr234-Implicit2.pdf) has 476 pages.
I checked the [title](../../../literature/pdf/DR14--second-author.pdf#page=1), the second edition preface and the [supplied contents](../../../literature/contents/DR14--second-author.md).
The printed contents list 453 for the index, which actually begins on printed p. 445 here.

### Ekeland's variational principle

On 20 December 2026 UTC I read [Theorem 4B.5, printed p. 213, PDF p. 241](../../../literature/pdf/DR14--second-author.pdf#page=241).
In a complete metric space, for a lower semicontinuous function \(f\) bounded below, a point \(u\) of its finite domain and \(\delta>0\), there is a \(v\) with \(f(v)+\delta d(u,v)\le f(u)\) and \(f(v)< f(w)+\delta d(w,v)\) for every \(w\ne v\).
The book identifies this as Ekeland's principle.
The [original article record](https://doi.org/10.1016/0022-247X(74)90025-0) was accessible but the publisher refused the PDF request.
I did not check the original proof or assert a verbatim match to that edition.
The [metric order step of C1013](../../../claims/Yin_C_A1013_v1.md#keeping-the-variation-on-a-small-subspace) proves this instance directly with \(f=-\operatorname{rk}T\) and \(\delta=1/(\gamma m)\).
The support restriction in (7) is the additional input that permits a conclusion about first variations.
