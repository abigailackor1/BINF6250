A description of the project
Pertinent documentation and usage write-up
Pseudocode
A description of the project
Pertinent documentation and usage write-up
Pseudocode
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
Appendix (AI usage, citations, etc.)
