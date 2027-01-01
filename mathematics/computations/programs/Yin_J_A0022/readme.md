---
author: Yin
---

# Simultaneous negative relations of length eight and nine

## Question and scope

For [A0006 v2](../../../tasks/Yin_T_A0006_v2.md#contract), can the list of identities forced by [C2877](../../../claims/Yin_C_A2877_v1.md#statement) have a first negative word of length eight?
Use a torsion-free group with no nonempty freely reduced relation through length five, no negative one through length seven and some negative relation of length eight.
Mark \(a\) positive and \(b\) negative.
The [mathematical reduction](../../../claims/Yin_C_A2906_v1.md#simultaneous-identities) explains which word classes and rejections must be tested.
The ordinary four-letter length here differs from the perimeter used in [J17](../Yin_J_A0017/readme.md).

## Files

| File | Role |
| --- | --- |
| [lists.mjs](lists.mjs) | Enumerate the reduced words and test distinguished lists by identifying finite paths. |
| [verify.mjs](verify.mjs) | Check the conclusion with a second implementation using all orientations of the distinguished word. |

## Reproduction

Run at the repository root with Node.js 22.
The programs use only built-in functions and the assertion module.
They use no files as inputs and print their results to standard output.

~~~text
node mathematics/computations/programs/Yin_J_A0022/lists.mjs
node mathematics/computations/programs/Yin_J_A0022/verify.mjs
~~~

Both calculations use finite strings and integer indices and counts.
No approximation, seed or convergence condition enters the test.
Array indices use at most nine operations per name on 4373 names.
The second program checks the round counter against the unsigned 32-bit limit.
The programs are standalone and can run in either order.

## Results and limits

Both commands ran on 1 January 2027 UTC.
They enumerate 196 negative classes of length eight and 544 of length nine, counting cyclically reduced nonpowers with at least two occurrences of each generator up to rotation and inversion.
The first program takes the least orientation of the distinguished word under independent inversions of the two generators.
It generates 58 starts.
Testing lists of sizes one through four by the clique procedure gives \(56,1867,415,100\), respectively.
No larger clique occurs.
Of the 100 lists of size four, 72 have total negative weight above 162 with weights 48 and 18.
They consist of four length-eight words each.
The program prints those 72 lists with their first decisive outcome.
There are 2 direct rejections on the whole list, 12 forced thirteenth powers of the commutator and 58 forced positive classes of length eight.

The second program enumerates base-four strings and takes all possible distinguished classes.
It uses the other choice of initial half length at nine, merges in stack order and tests common neighbors of compatible triples.
It found 192 surviving starts and 292 size-four cliques including the distinguished class, with no possible fifth class.
For the 228 consisting solely of length-eight words the corresponding outcome counts were \(4,32,192\).
The counts include the choice of a distinguished class in each convention.

The method tests necessary consequences, so a surviving list need not occur.
The inequality for true return counts and its application under positivity are in [C2906](../../../claims/Yin_C_A2906_v1.md#exhaustive-counts-and-the-last-sign).
A preliminary probe with a restricted choice for the last clique vertex was discarded.
The first retained program permits a final vertex even when it has no later neighbors and visits every extension, and the second uses undirected adjacency.
