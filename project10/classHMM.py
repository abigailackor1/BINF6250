import numpy as np
class HMM:
    """Class for HMM

        Attributes:
        init (dictionary): initial probabilities (probability of starting in each state) 
        trans (dictionary): transition probabilities (probability of moving from one state to another)
        emit (dictionary): emission probabilities (probability of observing a symbol in a given state)
        states (list): list of states
    """
    def __init__(self, init_probs, trans_probs, emit_probs):
        """Initialize the object.
        
        Args:
            init_pobs (dictionary): initial probabilities (probability of starting in each state) 
            trans_probs (dictionary): transition probabilities (probability of moving from one state to another)
            emit_probs (dictionary): emission probabilities (probability of observing a symbol in a given state)
        """
        self.init = init_probs
        self.trans = trans_probs
        self.emit = emit_probs
        self.states = list(emit_probs.keys())

    def viterbi(self, sequence):
        """Runs Viterbi algorithm for given sequence

        Args:
            sequence (string): DNA sequence to analyze

        Returns:
        log_probability_matrix (numpy matrix): observations x state (max log probability of that observation given previous log probabilities and state)
        traceback_matrix (numpy matrix): observations x state (row (state) that the max probability for that observation came from)
        """

        # create traceback matrix with 0's with correct size
        traceback_matrix = np.zeros([len(self.states), len(sequence)], dtype=int)

        # create probability matrix of 0's with correct size
        log_probability_matrix =  np.zeros((len(self.states), len(sequence)))

        # initialize first column using initial probabilities
        for row_num in range(len(self.states)):
            state = self.states[row_num]         # get state as its letter key
            log_probability_matrix[row_num, 0] = np.log(self.init[state] * self.emit[state][sequence[0]])

        # iterate through remaining columns, finding max probability at each row position
        for column_num in (range(1, len(sequence))):
            current_nucletotide = sequence[column_num]    # what is the observation
            
            # for each row in this coulumn
            for row_num in range(len(self.states)):
                current_state = self.states[row_num]    # what is the state of this row
                last_column = column_num - 1        # what is the last column (to get last probabilities)
                log_prob_dictionary = {}        
                
                # for each row (probability) in the last the column, calculate the probability of it producing the current state and observation, then take the max 
                for last_row_num in range(len(self.states)):
                    last_state = self.states[last_row_num]      # get last state as letter key
                    log_last_state_prob = log_probability_matrix[last_row_num, last_column]     # get probabilities from last column
                    log_prob =  log_last_state_prob + np.log(self.trans[last_state][current_state] * self.emit[current_state][current_nucletotide]) # calculate probabilites for current
                    log_prob_dictionary[last_state] = log_prob      # store probabilites in dictionary by last state that produced them   

                max_state = max(log_prob_dictionary, key=log_prob_dictionary.get)       # get last state (key) that produced the max probability 
                log_probability_matrix[row_num, column_num] = log_prob_dictionary[max_state]   
                traceback_matrix[row_num, column_num] = self.states.index(max_state)        # store the row (index) that produced the max probability

                                
        # Termination
        # Last State
        best_last_row = np.argmax(log_probability_matrix[:, -1])        
        best_prob = log_probability_matrix[best_last_row, -1]

        # Traceback (row = state)
        path_rows = [best_last_row]     # assign state at end to the highest probability at end 
        current_row = best_last_row
        for column_num in range(len(sequence) - 1, 0, -1):   # last column down to 1
            previous_row = traceback_matrix[current_row, column_num]        # use traceback matrix to determine previous states
            path_rows.append(previous_row)
            current_row = previous_row

        path_rows.reverse()
        path = [self.states[i] for i in path_rows]

        return path, best_prob, log_probability_matrix, traceback_matrix 
    
    def forward(self,sequence):

        """Runs the Forward algorithm for a given sequence.

          Args:
                sequence (string): DNA sequence to analyze

          Returns:
                log_forward_matrix: Matrix of Forward probabilities
                log_forward_probability
        """
        #initialize the first column in the forward probability matrix
        log_forward_matrix = np.full((len(self.states),len(sequence)),-np.inf ) # every position will begin from negative infinity
    
        
        for row_num in range (len(self.states)):
          
          state = self.states[row_num]
          log_forward_matrix[row_num, 0] = (np.log(self.init[state]) + np.log(self.emit[state][sequence[0]]))# multiplication becomes addition when using log
          # calculate the remaining columns
        for column_num in range(1, len(sequence)):
          for row_num in range(len(self.states)):
            current_state = self.states[row_num]
            log_contributions = []
            for previous_state in self.states:#recurse the function
              previous_row = self.states.index(previous_state)
              log_contribution = (log_forward_matrix[previous_row, column_num - 1] + np.log(self.trans[previous_state][current_state]))
              log_contributions.append(log_contribution)
            log_total_probability = np.logaddexp.reduce(log_contributions)

            log_emission_probability =np.log(self.emit[current_state][sequence[column_num]])

            log_forward_matrix[row_num][column_num]= log_total_probability + log_emission_probability
            log_forward_probability = np.logaddexp.reduce(log_forward_matrix[:, -1])
        return log_forward_matrix,log_forward_probability

    def backward(self, sequence):
        """
         Runs the Backward algorithm for a given sequence.

        Args:
        sequence (string): DNA sequence to analyze

         Returns:
        log_backward_matrix: Matrix of log backward probabilities
        log_backward_probability: Log probability of the sequence
         """

        # Initialize the backward matrix with negative infinity
        log_backward_matrix = np.full((len(self.states), len(sequence)), -np.inf)

        # The final column is initialized to log(1) = 0
        log_backward_matrix[:, -1] = 0

        # Calculate the remaining columns from right to left
        for column_num in range(len(sequence) - 2, -1, -1):
            for row_num in range(len(self.states)):
                current_state = self.states[row_num]
                log_contributions = []

                # Consider every possible next state
                for next_state in self.states:
                    next_row = self.states.index(next_state)

                    log_contribution = (np.log(self.trans[current_state][next_state]) + np.log(self.emit[next_state][sequence[column_num + 1]]) + log_backward_matrix[next_row, column_num + 1])
                    log_contributions.append(log_contribution)

            # Sum contributions using log-sum-exp
                log_backward_matrix[row_num, column_num] = (np.logaddexp.reduce(log_contributions))

        # Calculate the sequence log probability
            log_initial_contributions = []

        for row_num in range(len(self.states)):
           state = self.states[row_num]

           contribution = (np.log(self.init[state])+ np.log(self.emit[state][sequence[0]]) + log_backward_matrix[row_num, 0])

           log_initial_contributions.append(contribution)

        log_backward_probability = np.logaddexp.reduce(log_initial_contributions)

        return log_backward_matrix, log_backward_probability

    def forward_backward(self,sequence):
        # Get the Forward results
        log_forward_matrix, log_forward_probability = self.forward(sequence)

        # Get the Backward results
        log_backward_matrix, log_backward_probability = self.backward(sequence)
        #initialize the posterior matrix
        posterior_matrix = np.zeros((len(self.states), len(sequence)))
        for column_num in range(len(sequence)):
            for row_num in range(len(self.states)):
                log_posterior = (log_forward_matrix[row_num, column_num] + log_backward_matrix[row_num, column_num] - log_forward_probability)

                posterior_matrix[row_num, column_num] = np.exp(log_posterior)

        return posterior_matrix

    


           
           



        