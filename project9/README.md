# Introduction
This project focuses on implementing three fundamental algorithms used with Hidden Markov Models the Forward algorithm, Backward algorithm, and Forward–Backward algorithm using Python.The Forward and Backward algorithms calculate the likelihood of an observed sequence under a given HMM. The Forward algorithm processes the sequence from left to right, while the Backward algorithm works from right to left. The Forward–Backward algorithm combines the results of both approaches to calculate the posterior probability of each hidden state at every position in the observed sequence.The algorithms are implemented within an object-oriented Python HMM class, building on the implementation developed in the previous project. NumPy is used for numerical computations, including log-space calculations and the log-sum-exp operation to reduce numerical underflow when working with very small probabilities.Through this project, we explore how HMMs can be used to evaluate observed biological sequences and infer the hidden states that may have generated them. 

# Pertinent documentation and usage write-up
### Requirements

The project is implemented in Python and uses NumPy for numerical computations.

Before running the code, ensure that Python and NumPy are installed.


### Implementation

The algorithms are implemented as methods within the `HMM` class. The class is initialized using three dictionaries:

- `init_probs`: Contains the initial probabilities of the hidden states.
- `trans_probs`: Contains the transition probabilities between hidden states.
- `emit_probs`: Contains the emission probabilities of observations given each hidden state.

The class includes the following methods:

| Method | Description |
|---|---|
| `forward(sequence)` | Calculates the log probability of an observed sequence using the Forward algorithm. |
| `backward(sequence)` | Calculates the log probability of an observed sequence using the Backward algorithm. |
| `forward_backward(sequence)` | Calculates the posterior probability of each hidden state at every sequence position. |

### Usage

The project can be run using Visual Studio Code or another Python-compatible development environment.

1. Open the project folder in Visual Studio Code.
2. Ensure that Python and NumPy are installed.
3. Open the Python notebook or script containing the `HMM` class implementation.
4. Run the cell containing the class definition.
5. Initialize an HMM object by providing the initial, transition, and emission probability dictionaries.
6. Define an observed sequence to analyze.
7. Call the desired method (`forward()`, `backward()`, or `forward_backward()`) to execute the corresponding algorithm.

For example:

```python
# Initialize the HMM
hmm = HMM(init_probs, trans_probs, emit_probs)

# Define an observed sequence
sequence = "ATGCAA"

# Run the Forward algorithm
forward_matrix, forward_probability = hmm.forward(sequence)

# Run the Backward algorithm
backward_matrix, backward_probability = hmm.backward(sequence)

# Run the Forward–Backward algorithm
posterior_matrix = hmm.forward_backward(sequence)
```


## Dependencies
-Numpy

# Pseudocode

# Output and Reasoning 
The Forward and Backward methods return their respective log probability matrices and the log likelihood of the observed sequence. The Forward–Backward method returns a posterior probability matrix showing the probability of each hidden state at every sequence position.

### Expected Results and Validation

The implementation can be checked using the following conditions:

1. The Forward and Backward algorithms should return approximately equal log sequence probabilities.
2. The Forward–Backward algorithm should return a posterior probability matrix with one row per hidden state and one column per observation.
3. The posterior probabilities across all hidden states at each sequence position should sum to approximately 1.

These checks help verify the consistency of the calculations and the correctness of the posterior probability estimates.

### Numerical Stability

The Forward and Backward algorithms use log probabilities to reduce numerical underflow when multiplying very small probabilities. The `np.logaddexp.reduce()` function is used to perform log-sum-exp calculations when combining probabilities.

The Forward–Backward algorithm converts the resulting log posterior probabilities back into ordinary probabilities using `np.exp()`.


# Reflection
 Reflection narrative that describes what went right, what went wrong, what you didn't understand, how it could have been better, and how you could have been better.
## Successes

This project was a valuable learning experience because it challenged us to move beyond understanding Hidden Markov Models theoretically and implement their algorithms in Python. Overall, we were  able to successfully implement the Forward, Backward, and Forward–Backward algorithms, but the process involved several challenges that helped us identify areas where I need to improve.One of the things that went well was our ability to build on the HMM class from the previous project rather than starting from scratch. We gradually developed a better understanding of how the three algorithms work and how they relate to one another. We are particularly pleased that we managed to implement the algorithms in log space using NumPy's `np.logaddexp.reduce()` function to address numerical underflow. We also successfully verified that the Forward and Backward algorithms produced approximately equal sequence log probabilities. Finally, we were able to validate the Forward–Backward algorithm by confirming that the posterior probabilities across hidden states summed to approximately one at every sequence position.

## Struggles
We encountered difficulties translating the mathematical equations into working Python code. One of the biggest challenges was understanding how to correctly implement the Forward and Backward recurrences, particularly knowing which states and observations to use when calculating transition and emission probabilities.Also struggled to initialize the last column in the backward matrix with 1 when using log. At one point, the posterior probability matrix contained zeros for one of the hidden states because a calculation was placed outside the inner loop. This showed us how small programming mistakes can significantly affect algorithmic results.Another weakness in our implementation is the lack of sufficient input validation and error handling. We overlooked the importance of including checks to ensure that the input sequence and probability dictionaries are valid before running the algorithms. For example, we should have included conditions to check for an empty sequence, unknown observation symbols, and invalid probability distributions, raising a `ValueError` when these conditions are not satisfied. Without these checks, the methods could encounter unexpected inputs and produce errors that would be difficult to identify. This made me realize that implementing an algorithm involves more than translating mathematical equations into code; it also requires anticipating potential input errors and ensuring that the program handles them appropriately. 

## Leader
It took me some time to understand conceptually how to code in a more mathematically savvy way. Due to the consistent use of logarithms within these function I felt I had to do some diving to ensure I was understanding what these aspects of the functions were doing and why that was essential for the output. 

As the group leader I still struggled a bit with properly creating and linking the repo but it was quickly solved after the error was found in my source branches.

I feel much more confident in my overall understanding of HMMs and the individual peices that they are composed of the more of this project I work on. 

## Collaborators
###Bessie
At the beginning, I did not fully understand why the Forward algorithm uses summation across possible paths while the Viterbi algorithm identifies the most likely path. I also needed clarification on why calculations in log space require addition instead of multiplication and why the log-sum-exp operation is necessary when combining probabilities. Another concept that took time to understand was the purpose of the Forward–Backward algorithm. I initially confused the normalization of posterior probabilities, where the probabilities across hidden states sum to one, with proof that the HMM itself was correct. Through working through examples, I learned that normalization confirms that the posterior probabilities form a valid probability distribution, but does not independently establish that the model is correct. I believe the implementation process could have been more efficient if I had more experience using nested loops and array indexing when writing Python code. I could also have tested each method with smaller examples before combining them into the complete Forward–Backward algorithm. More systematic testing of matrix dimensions, loop placement, and intermediate calculations would have helped me identify errors earlier.Overall, this project improved my understanding of Hidden Markov Models, numerical stability, and the relationship between mathematical concepts and their computational implementation. Although I encountered difficulties, debugging these issues and validating my results gave me greater confidence in implementing bioinformatics algorithms independently.

  
# Referecnes and Appendix (AI usage, citations, etc.)
Used Claude AI : to figure out how to initialize the last column in the backward matrix and where to start from                    in the reccurence
               : to write the the pertinent documentation and usage write up


