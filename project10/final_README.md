# Introduction

In this project we attempted to implment the Baum-Welch (BW) algorithm for model estimation. The BW algorithm uses the previously created algorithms (forward, backward, and forward backward) and HMM class structure to take observational data and predict a model. This is done by through a series of parameter estimations followed by maximizations, until the model paramaters converge on a maximum-likelihood estimisation. 

# Dependencies
-Numpy

# Usage
The idea with our code was that the user would provide a guess set of model parameters, which would then be optimized and updated if BW was run. This would be done by providing a sequence of DNA strings. In additon to simplifying the code, providing start paramaters explicitly is often more desirable than a random starting point. We provided a short test dataset to show how the code was meant to be run. 

# Pseudocode

```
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

    Initialize initial probabilities 

    Initialize transition probabilities 

    Initialize emission probabilities 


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

```  

# Successes
One major success in this project was that we struggled a lot. We struggled both individually and in a group setting, and this helped us come to a better undersanding of the BW algorithm. In terms of deliverables, we were able to write what we beleive to be a mostly-functional BW algorithm. It is able to interate through sequnces, update probabilities, and converge. However, It doesnt seem to reproduce the desired results. This could be a limitation of our small test dataset of a larger issue. As a result, to become functional it could need anything on the spectrum between better data and a full re-work. Consequenly, we look forward to all feedback that can be given to help us improve it. 

# Struggles
We had a lot of struggles in this module, culminating in us not having a working program. Furthermore, in this module and the previous two, we attempted to create a basic program that works before creating a optimized one. Consequenly, in the whole scope of the project our HMM class is lacking in a number of aspect, including: no working BW algorithm, no pseudocounts added for observations not seen in training data, and no error handling if input data does not match the expected model. Specifically in regard to the BW algorithm, it would have been good to have the algorithm be run multiple times with the best model kept. This would avoid any issues with local maxima seen in the training data. 

These shortcoming of our code were driven largely by the cenceptual difficulty of the poject. It was harder to understand and absorb the material, which meant less time for coding. Additionally, the entire group was stretched thin this week given the busy end of the semester. 

Some specific challenges we faced were: refactoring code, managing probabilities in log/not log space, understanding what constitutes an iteration, calculating initial and transition probabilities, and managing data. In terms of refactoring code, we changed our old forward_backward code to return the forward, backward, and forward backward matrices. Originally we had BW running all three of these methods seperately for each sequence in each iteration. However, forward_backward runs forward and backward. This meant we had set up the program to do double the amount of matrix computation than it needed to do, which would likely have been a problem due to how many times it would have been run. Additionally, we originally had some cross-over between probabilites in log and not log space. BW and forward_backward deal mostly in not log probabilities, however, BW relies on log probabilites from the forward and backward matrices. This was originally something we overlooked, but eventually we changed it so non-log probabilites were exponentiated immediately. Another problem was conceptualizing what an iteration actually entailed. The lecture made it seem like one iteration went through one sequence and updated probabilities, however, this is not the case. One iteration actually means going through all the sequences and updating the probabilities. Also, writing code to update the initial and transition probailities was a challenge. Transition was challenging because it was fairly complicated and involved keepling track of a lot of iterations. On the other hand, updating the intitial probabilites was challennging because we didn't see any notes on how to do it in the lecture slide. Finally, we struggled with managing the data for updating probabilites in the BW algorithm. Unlike in the previous modules where we used numpy arrays after initializing the model, in this project we stuck with dictionaries. We originally thought about using arrays again, but because the form of the output was meant to be an updated model, it made more sense to keep everything as dictionaries. Consequently, we had to create a helper function to do some arithmetic in dictionary form. 

# Personal Reflections
## Group Leader: 

### Abby
This project was defiantly the hardest for me to understand out of the HHM module just because of all of the arithmetic and use of greek lettering that made things confusing. I have a hard time conceptually with things that are not definite like imaginary numbers but I eventually feel like I grasped the content. It was helpful to go through my notes and do my own additional research to understand this algorithm to the point I felt confident to code it. 

## Group Members:
### Jake (Matthew):
I had a hard time with a number of parts of this project. Most significant was a conceptual issue. I didnt understand that one iteration was meant to go through all the training data and then update the model. The way the lecture was presented made it seem to me like one iteration went through one sequence and then updated the model. That being said, I do remember Marcus saying that there should be many E staps and one M step, At the time, I didn't understand what he meant by that, but now see how it fits with multiple sequence processing in each iteration. Additionally, similar to the last two porjects, I found the implementation of some of the formulas to be quite difficult. Keeping track of where where you are and what you need is challenging when you are juggling so many different iterations and matrices. Finally, I had some GitHub challenges regarding creating and synching my local branch to the leader's repo. 

###bessie:
This project was a little bit easier for me to understand however i really had a difficult time trying to describe it to my group members when we met hence ,the difficulties in writing one pseudocode .Because of my limited experience with python when we were going over our implementation write-up we had so many  conflicting ideas and approaches to write in the program.However, managed to get our ideas into one working python program .Overall, this implementation strengthened my understanding of Hidden Markov Models and gave me more confidence in working with probabilistic algorithms. I realized that understanding the mathematics is only one part of implementing an algorithm; translating those equations into working code requires careful attention to indexing, loops, data structures, and validation. Although I still find it challenging to translate some mathematical expressions into code efficiently, working through Baum–Welch helped me become more comfortable breaking a complex algorithm into smaller steps, testing each part, and debugging problems along the way. It also gave me a better appreciation of how HMMs can be applied to biological sequence analysis.

# Appendix (AI usage, citations, etc.)
### AI usage
Claude, Sonnet 5.5, was used in this project

#### Group
-Example BW code was generated. This ended up not being useful due to its density (complexity) and the fact that it didn't use our previous HMM structure. 
-It was also used to debug the final code. 

#### Jake
Explained:  
-terms in the transition formula from the lecture slides  
-wether one iteration meant going through one sequence or all the sequences once  
-how to get the total probability value that we were trying to maximize 
-how to fix GitHub branch issues

Generated:  
-small test dataset using standard model from previous modules

#### Justification 
Improved efficiency by providing clarity on a number of technical and conceptual issues. Also by preventing the need to write code to generate data to put into our program. 

### References
1. Anthropic. (2026). *Claude Sonnet 5.5* [Large Language Model]. https://claude.com/ 


