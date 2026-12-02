# Introduction
This project focuses on implementing three fundamental algorithms used with Hidden Markov Models the Forward algorithm, Backward algorithm, and Forward–Backward algorithm using Python. The Forward and Backward algorithms calculate the likelihood of an observed sequence under a given HMM. The Forward algorithm processes the sequence from left to right, while the Backward algorithm works from right to left. The Forward–Backward algorithm combines the results of both approaches to calculate the posterior probability of each hidden state at every position in the observed sequence. The algorithms are implemented within an object-oriented Python HMM class, building on the implementation developed in the previous project. NumPy is used for numerical computations, including log-space calculations and the log-sum-exp operation to reduce numerical underflow when working with very small probabilities.Through this project, we explore how HMMs can be used to evaluate observed biological sequences and infer the hidden states that may have generated them. 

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
# Pseudocode
class HMM:
 def __init__(init_probs, trans_probs, emit_probs)
        self.init = init_probs
        self.trans = trans_probs
        self.emit = emit_probs
        self.states = list(emit_probs.keys())

    Allow us to access necasary probabilities and matrices. 
    Self.states gives a list of states, where the index of each state in the list is its row in the two matrices. Allows conversion. 

 def forward(sequence):

    CREATE forward matrix of the size states * sequence length

    INITIALIZE first row of forward matrix using initial probabilities (only column 0)
    for row number in rows of forward matrix:
        determine state using self.states
        calculate log prob at that position [row number, 0] and add it to forward matrix: use state, initial/emission probabilities, and the observation (sequence[0])

    ITERATE
    for each remaining column
        get the current observation (sequence[column])

        for each row in that column
            this is the "current position"
            determine state using self.states
            determine what the last column number was
            create a list to store the probabilities of current state and observation coming from a previous state 

            for each row in last column
                these are the "past positions"
                determine state using self.states
                get past position's prob sum value using it's coordinates and forward matrix
                get current prob coming from this past sum prob: multiply past prob sum * currrent prob (using tansition and emition probabilities)  
                store prob in list
            
            sum list
            store sum of probabilites in forward matrix

    TERMINATION
    total prob = sum last column in forward matrix

    RETURN
    total prob and forward matrix

  def reverse(sequence):

    CREATE reverse matrix of the size states * sequence length

    INITIALIZE first row of reverse with 1's

    ITERATE
    for each remaining column starting from the last up to the first
        get the current observation (sequence[column])

        for each row in that column
            this is the "current position"
            determine state using self.states
            determine what the last column number was (this column + 1)
            create a list to store the values of current state and observation coming from a previous states 

            for each row in last column
                these are the "past positions"
                determine state using self.states
                get past position's backward value using it's coordinates and reverse matrix
                get current backward value component coming from this past backward value: tansition * past emission * past backward value (using tansition and emition probabilities)  
                store prob in list
            
            sum list
            store sum of probabilites in reverse matrix

    TERMINATION
    Do the same thing to the first column but with initial probabilities instead of transition probabilities
    Sum the two values to get total probability

    RETURN
    total prob and reverse matrix

    def forward_backward(sequence):
        call forward
        call backward
        multiply resulting matrices and divide by total probability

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
## Successes

This project was a valuable learning experience because it challenged us to move beyond understanding Hidden Markov Models theoretically and implement their algorithms in Python. Overall, we were  able to successfully implement the Forward, Backward, and Forward–Backward algorithms, but the process involved several challenges that helped us identify areas where we need to improve. One of the things that went well was our ability to build on the HMM class from the previous project rather than starting from scratch. We gradually developed a better understanding of how the three algorithms work and how they relate to one another. We are particularly pleased that we managed to implement the algorithms in log space using NumPy's `np.logaddexp.reduce()` function to address numerical underflow. We also successfully verified that the Forward and Backward algorithms produced approximately equal sequence log probabilities. Finally, we were able to validate the Forward–Backward algorithm by confirming that the posterior probabilities across hidden states summed to approximately one at every sequence position.

## Struggles
We encountered difficulties translating the mathematical equations into working Python code. One of the biggest challenges was understanding how to correctly implement the Forward and Backward recurrences, particularly knowing which states and observations to use when calculating transition and emission probabilities. Also we struggled to initialize the last column in the backward matrix with 1 when using log. At one point, the posterior probability matrix contained zeros for one of the hidden states because a calculation was placed outside the inner loop. This showed us how small programming mistakes can significantly affect algorithmic results. Another weakness in our implementation is the lack of sufficient input validation and error handling. We overlooked the importance of including checks to ensure that the input sequence and probability dictionaries are valid before running the algorithms. For example, we should have included conditions to check for an empty sequence, unknown observation symbols, and invalid probability distributions, raising a `ValueError` when these conditions are not satisfied. Without these checks, the methods could encounter unexpected inputs and produce errors that would be difficult to identify. This made us realize that implementing an algorithm involves more than translating mathematical equations into code; it also requires anticipating potential input errors and ensuring that the program handles them appropriately. 

Finally, we also had some GitHub issues. These issues were mostly for our collaborators, who were trying to sync the newly created Project9_PR branch from the team leader's repository. Despite everyone eventually got it to work with no apparent issues, we still feel like our repository may not be the cleanest.

## Leader
### Abby
It took me some time to understand conceptually how to code in a more mathematically savvy way. Due to the consistent use of logarithms within these function I felt I had to do some diving to ensure I was understanding what these aspects of the functions were doing and why that was essential for the output. 

As the group leader I still struggled a bit with properly creating and linking the repo but it was quickly solved after the error was found in my source branches.

I feel much more confident in my overall understanding of HMMs and the individual peices that they are composed of the more of this project I work on. 

## Collaborators
### Bessie
At the beginning, I did not fully understand why the Forward algorithm uses summation across possible paths while the Viterbi algorithm identifies the most likely path. I also needed clarification on why calculations in log space require addition instead of multiplication and why the log-sum-exp operation is necessary when combining probabilities. Another concept that took time to understand was the purpose of the Forward–Backward algorithm. I initially confused the normalization of posterior probabilities, where the probabilities across hidden states sum to one, with proof that the HMM itself was correct. Through working through examples, I learned that normalization confirms that the posterior probabilities form a valid probability distribution, but does not independently establish that the model is correct. I believe the implementation process could have been more efficient if I had more experience using nested loops and array indexing when writing Python code. I could also have tested each method with smaller examples before combining them into the complete Forward–Backward algorithm. More systematic testing of matrix dimensions, loop placement, and intermediate calculations would have helped me identify errors earlier.Overall, this project improved my understanding of Hidden Markov Models, numerical stability, and the relationship between mathematical concepts and their computational implementation. Although I encountered difficulties, debugging these issues and validating my results gave me greater confidence in implementing bioinformatics algorithms independently.

### Matthew (Jake): 
I found the algorithms this week to relatively easy to implement but hard to understand conceptually. In particular, I found the backward algorithm challenging. This was especially evident when I was writting comments. I knew what I needed to do but had a hard time describing what the numbers actually meant as probabilites. With that in mind, the comments are my best attempts to explain but likely have mistakes. Also, I again relied on the HMM primer when writting my code (Sherman 2026). One thing I enjoyed this week was how the algorithms can all be used to check the work of the others. It was very satisfying to see the total probabilites from forward and backward be the same.  
  
  
# Referecnes and Appendix (AI usage, citations, etc.)
Used Claude AI : to figure out how to initialize the last column in the backward matrix and where to start from                    in the reccurence
               : to write the the pertinent documentation and usage write up

## References
1. Sherman, M. D. (2026). *A primer on HMMs: From one picture to five algorithms* [Class handout]. Canvas@NEU. https://canvas.northeastern.edu/

