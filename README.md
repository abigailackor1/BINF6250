A description of the project:

Your group will demonstrate your understanding of hidden Markov models by implementing the Baum–Welch algorithm for parameter estimation, as an expectation–maximization approach to learning HMM parameters.

Why you are building it
Most HMMs used in genomics are not specified by hand; they are learned. ChromHMM learns its chromatin-state model directly from genome-wide histone-mark data, with no labelled examples, and the states it discovers turn out to correspond to promoters, enhancers, transcribed regions, and repressed domains (Ernst & Kellis, 2010). phastCons likewise fits its phylogenetic HMM to genome-wide alignments by maximum likelihood before predicting conserved elements (Siepel et al., 2005). Profile HMMs, which you will build in Project 11, were themselves first trained from unaligned protein sequences using this kind of expectation–maximization (Krogh et al., 1994). Implementing Baum–Welch is how you learn what "the model learned the states" really means, and how fragile that can be.

Key features:

Unsupervised learning: estimates model parameters without labelled training data.

Maximum likelihood: finds parameters that increase the probability of the observations.

Iterative refinement: progressively improves parameter estimates.

Convergence guarantees: each iteration never decreases the likelihood, and the procedure converges to a stationary point (typically a local optimum) of the likelihood function.

Algorithm structure:

Initialization:

Start with initial guesses for the transition, emission, and initial probabilities.
Set up convergence criteria and pseudocounts to prevent zero probabilities.

Expectation step (E):

Run the Forward–Backward algorithm on the training sequences.
Calculate expected counts for transitions and emissions.
Compute posterior probabilities for each state at each position.
These expected counts represent how often each transition and emission is used to generate the observed sequences.

Maximization step (M):

Update the model parameters based on the expected counts.
Re-estimate the initial, transition, and emission probabilities from the expected counts.
Normalize to ensure valid probability distributions.
Scale values to prevent numerical underflow.
Iteration and convergence

Repeat the E and M steps until the convergence criteria are met.
Monitor likelihood improvement between iterations.
Handle multiple observation sequences appropriately.
Applications beyond sequence analysis

Sensor data analysis: learning patterns in noisy sensor readings.
Customer behavior modeling: discovering hidden customer states.
Anomaly detection: learning normal patterns to identify deviations.
Robot motion planning: learning state-transition models from observations.
Computational considerations

Convergence criteria: determining when parameter updates are sufficiently small.

Multiple local optima: results depend on the initial parameter values.

Computational intensity: every iteration runs Forward–Backward on every sequence.

Pseudocounts: preventing zero probabilities in parameter updates.

Pertinent documentation and usage write-up

Pseudocode
Baum-Welch 
import numpy as np
from classHMM import HMM
 we have two states (E,I)
suppose we have a number of observations (A,C,T,G)
def baum_welch:

INPUT:
    Observed sequences
    Number of hidden states
    Number of observation symbols
    Maximum number of iterations
    Convergence threshold

INITIALIZATION:

    Initialize initial probabilities using Dirichlet distribution

    Initialize transition probabilities using Dirichlet distribution

    Initialize emission probabilities using Dirichlet distribution


REPEAT:

    EXPECTATION STEP (E-STEP):

        Initialize expected counts

        FOR each observed sequence:

            Run Forward algorithm
            Run Backward algorithm

            Calculate gamma (posterior state probabilities)

            Calculate xi (posterior transition probabilities)

            Accumulate expected counts for:
                Initial states
                State transitions
                State emissions


    MAXIMIZATION STEP (M-STEP):

        Update initial probabilities using expected initial-state counts

        Update transition probabilities using expected transition counts

        Update emission probabilities using expected emission counts


    Calculate new log-likelihood

    Calculate change in log-likelihood


UNTIL:
    Change in log-likelihood is below convergence threshold
    OR maximum number of iterations is reached


OUTPUT:
    Updated initial probabilities
    Updated transition probabilities
    Updated emission probabilities

    
Reflection narrative that describes what went right, what went wrong, what you didn't understand, how it could have been better, and how you could have been better.

Group Leader:

This project was defiantly the hardest for me to understand out of the HHM module just because of all of the arithmetic and use of greek lettering that made things confusing. I have a hard time conceptually with things that are not definite like imaginary numbers but I eventually feel like I grasped the content. It was helpful to go through my notes and do my own additional research to understand this algorithm to the point I felt confident to code it. 

Group Members:

Appendix (AI usage, citations, etc.)
