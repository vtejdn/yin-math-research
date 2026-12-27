# The Error Correction Zoo

## Unaudited discovery overview

The online reference edited by Victor V. Albert and Philippe Faist organizes codes by their parameters, constructions and relations.
The [description of the Hamming code](../../../literature/pdf/AF26/hamming.html#description) gives the binary check matrix with all nonzero columns of length \(r\) taken once.
For \(r\ge2\) it also describes [extension by a parity bit](../../../literature/pdf/AF26/extended_hamming.html#description), giving length \(2^r\) and minimum distance four.
The [description of perfect codes, equation (1)](../../../literature/pdf/AF26/perfect.html#eq--1opqm) states the Hamming or sphere-packing bound, with equality characterizing perfect codes.

<a id="yin-returns"></a>
## Yin

On 27 December 2026 UTC I checked the Description sections of the online [Hamming](https://errorcorrectionzoo.org/c/hamming#description), [extended Hamming](https://errorcorrectionzoo.org/c/extended_hamming#description) and [perfect](https://errorcorrectionzoo.org/c/perfect#description) code entries.
Their text and formulas are present in the selected HTML originals.
Only those passages were used, without reliance on a PDF edition or on the site's interactive features.
The [editors' citation](https://errorcorrectionzoo.org/about) identifies the 2026 reference.

For the comparison of sampled Bernoulli words in F0012, the even parity check adds a leading one to each check column and allows one extra column with zero lower part.
Thus all \(2^r\) columns \((1,\alpha_i)\) give the extended Hamming checks, and any smaller selection comes from fixing unused coordinates to zero and deleting them.
A nonempty fiber of the checks is a translate of their kernel.
For \(m\) bits and distance at least three, equation (1) with \(q=2\), \(t=1\) gives \(K(m+1)\le 2^m\) for the number \(K\) of allowed words.
The application proves both the separation and the disjoint-ball count directly.
This source supplies the standard terminology and attribution.
The Hamming entries list [Ham50](https://doi.org/10.1002/j.1538-7305.1950.tb00463.x) among their references.
I verified its bibliographic identity through Crossref only and rely here on the secondary descriptions.
