1. A description of the project

Your group will demonstrate your understanding of hidden Markov models by implementing the Forward, Backward, and Forward–Backward algorithms for calculating sequence likelihoods and posterior probabilities. Extend the HMM code you began in Project 08.

Why you are building it:

A single best path says nothing about how confident the model is. Posterior probabilities do. The phastCons conservation scores displayed in genome browsers come from a two-state phylogenetic HMM ("conserved" versus "non-conserved"), and the score at each base reflects the model's probability that the base lies in a conserved element (Siepel et al., 2005). In protein homology search, HMMER3 relies on full Forward/Backward computations, accelerated with a scaling technique, to score how well a sequence fits a profile summed over all possible alignments rather than only the best one (Eddy, 2011). The quantities you compute here are the ones those tools report.



2. Pertinent documentation and usage write-up

Algorithm structure
Forward algorithm
Initialize with the initial probabilities and the first observation.
Recursively calculate joint probabilities by summing over all possible previous states.
Compute the total sequence probability by summing the final column.
Backward algorithm
Initialize the final position with a value of 1 for all states.
Recursively calculate conditional probabilities, working from the end to the beginning.
Combine with the initial probabilities to get the sequence likelihood.
Forward–Backward algorithm
Calculate both the forward and backward matrices.
Combine them to compute the posterior marginal probability for each state at each position.
Normalize to ensure a valid probability distribution.
Applications beyond sequence analysis
Protein structure prediction: calculating the likelihood of secondary structures.
Financial time series: detecting hidden economic states.
Natural language processing: word sense disambiguation.
Gesture recognition: identifying patterns in motion data.
Computational considerations:
Space efficiency: matrices can be optimized for memory usage.
Numerical stability: prevent underflow with scaling techniques.
Validation: Forward and Backward should yield (nearly) identical sequence probabilities.

3. Pseudocode

4. Reflection narrative that describes what went right, what went wrong, what you didn't understand, how it could have been better, and how you could have been better.
  
7. Appendix (AI usage, citations, etc.)


