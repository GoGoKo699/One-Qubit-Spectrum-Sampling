# How the results fit together

[Overview](../README.md) · [Sources](../references/RELATED_WORK.md) · [Checks](../verification/README.md)

Imagine a detector that sees one unexpected outcome in a long run. An axis estimate from the same run can be slightly wrong. That alone could account for the outcome. A coherent comparison can instead look for an amplitude that no common tilt can produce.

| Question | Where the argument lives |
| --- | --- |
| What would a perfectly aligned detector report? | [Count theorem and access model](model.md) |
| What fits in the memory? | [Contrast instrument, finite power and rolling SWAP](receiver.md) |
| How can the same apparatus handle both rare and ordinary outcomes? | [Pilot, trigger, two counting rules and classical padding](sampler.md) |
| Why can a nearly maximally mixed state defeat every measurement? | [Reflected count distributions](boundary.md) |
| Can feedback within or between small groups recover the loss? | [Symmetric comparison, posterior bound and stopped blocks](blocks.md) |

For the **binary test**, read the receiver and block arguments together. The exact contrast formula explains how to keep a pure source silent. An unknown direction can be learned from preceding measurement records, so a bound on a single fixed measurement would leave a gap. The block argument limits how concentrated that learned direction can become.

For **spectrum sampling**, start with the count theorem. The receiver supplies the rare branch, and the sampler proves that a paid pilot, a trigger and missing trials can all be accommodated. The reflected experiment proves the matching necessity. Uniform approximation controls every bounded decision based on the count, including tests chosen after data collection.

A group size limit and a storage limit constrain different parts of an experiment. A comparison can extend across many arrivals while retaining only two amplitudes. An arbitrary measurement on a fixed number of copies must finish its comparison when the group ends.

## Changing the requested random variable

[Sampling the spin law](schur.md) compares the second row to the minority count wherever the scaled eigenvalue gap diverges. Near the maximally mixed state a different receiver measures coherent states on growing blocks. A virtual preparation argument controls all exact label probabilities together. The converse uses a decision on the label itself, so it still applies when a count is no longer the goal.
