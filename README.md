# Option B: Gibbs sampling, revisited 

### Note for transparency
Some of us missed the primer with requirments for project 11 option B unitl late in the week. As a result, some of the design decisions are justified post-hoc. That being said, we think they are resonable. The pseudocode was also written after the code. 

# Introduction

In this project we made another pass at Gibbs sampling. Starting from a clean slate and armed with all the algorithmic knowledge and coding skills we have gathered over the course of the semester, we attempted to make a more robust, complete, and justifiable implementation than in week 3. 

# Pseudocode

Args
+ seqs (str list): a list of sequences, not necessarily in same lengths
+ k (int): the length of motif to find
+ seed (int, default=None): seed for the random module
+ n_restarts (int, default=3): independent runs from new random starts; best one is kept
+ max_sweeps (int, default=30): maximum passes over ALL sequences per restart
+ patience (int, default=3): stop a restart after this many sweeps with no new best IC
+ max_updates (int, default=250000): cap on single-sequence updates per restart, so huge
    datasets (e.g. 90k NRF1 peaks) get fewer sweeps instead of running for hours
```
VALIDATE INPUT

Make sure n_restarts, max_sweeps, patience, and max_updates are > 1

INITIALIZE

create: site_lists and kmer_lists lists to fill
-parallel lists of lists
-each list represents a DNA sequence
-each index in a given list in site_lists contains a tuple (start position, strand)
-each matching index in a given list in kmer_lists gives the sequence corresponding to that tuple

for each sequence:

    make sub lists sites and kmers that will populate site_lists and kmer_lists for this sequence
    make sure all characters in DNA alphabet
    
    for each position in this sequence:

        extract a k-lengthed motif window from it
        append the tuple (position, +) to sites
        append window to kmers
        also append tuple (position, -) to sites
        get reverse complement of window seq and add to kmers

    add sites and kmers to sites_list and kmer_lists if sequence had valid sites

make sure there is at least some valid input sequences
        
determine how many sweeps (iterations) can be done per restart given the max_updates
-max updates puts an upper limmited on the amount of computational work you want to do (good for keeping runtime in check)
-then number of sweeps per restart can be calculated from it
-restart is essentially an independent run of the program

ITERATE

create: best_ic and best_pfm to updare for each restart

for each restart:

    create: current and motifs list
    -currrent is a list containing a random start motif (specific position and strand) for each sequence
    -current is created by chosing a random start site index from site_list for each sequence
    -motifs is a list of kmers corresponding to the chosen start sites
    -therofe, background is one motif (specific position and strand) for each sequence

    calculate pfm and then ic from all motifs 
    set them to run best so far (for all restarts)

    for each sweep (iteration over all sequences):

        create: random order list to hold out sequences

        for each sequence in the random order:

            get the pfm and pwm without its random held-out motif
            using this pwm, iterate through every motif (forward and reverse strand) of the held out sequence and score them
            convert score to weights to probailities by converting out of log space and dividing by total
            use probabilities to chose new motif for the held out sequence (weighted random choice)
            update current and motifs list
            calculate total pfm with updated motif

        print status of sweep (what restart, what sweep ic, sites changes)

        TERMINATE RESTART

        after each sweep calculate ic on pfm
        if ic is greater than previous best ic within a tolerance:
            update it
        if ic didn't change with sweep:
            keep track of lack of change
        if more than three sweeps without change:
            break

    TERMINATE PROGRAM

    after every restart keep track of best ic and best pfm
    at end return the best of all restarts
```

# Alternative Approach: Major Changes From Gibb 1
Changes from all or some of group member's original code. 

**What**: Sweep-based Gibbs sampler
+ **Why**: The sweep-based Gibbs sampler changes the definition of an iteration. In the original Gibbs sampling procedure, one iteration was one update of a random motif selected from a random sequence. With the sweep-based approach, one iteration is one update of all the selected motifs from all sequences. Our implementation still allows for fine-tuning of the exact number of updates through the max_updates paramater. For instance, setting this to 10,000 would have similar results to the previous implementation. This 10,000 update cutoff would be reflected in the total number of sweeps (iterations through all the sequences) that could be performed. The sweep-based approach has the benifits of selecting number of motif updates through max_updates, while also systematically ensuring all motifs are updated. It keeps randomness while ensuring no sequences are neglected.

**What**: Reverse complement consideration
+ **Why**: Some of us had previously had code that did not consider the reverse complement of the DNA sequences. This limits the power of the Gibbs sampler to accurately find motifs, which can be on both strands.

**What**: Multiple testing
+ **Why**: The Gibbs sampler is run multiple times (restarts) until convergence or a max number of updates is acheived. As Gibbs sampling is fundementally random, it can be prone to finding local maxima instead of global maxima. Running Gibbs multiple times and returning the best result helps to mitigate this problem. 

**What**: Start site and Kmer precomputation
+ **Why**: All start sites and kmers for all kmers are precomputed for all sequences. They then just need to be looked up for use in the code. Getting some of the computation out of the way early has pros and cons, however, we beleive it is a net benifit to our algorithm. This benifit compounds over the increased number of iterations our sweep-based sampler is designed to do. 

**What**: Not building the PFM from scratch for each held out sequence
+ **Why**: It is computationaly expensive to recalculate the pfm for all motifs besides the held-out one for each held-out sequence. To remedy this, we simply update a running pfm by subtraction the pfm from just the held-out sequence. To get the toal again after updating the hel-out sequnece, its pfm can be recalculated and added back in. 

# Output 

New Project Output:

CCTCCT is the reverse complement of AGGAGG, so it is the same motif read from
the opposite strand. Because both strands are scored, a motif set that is all
AGGAGG and the mirror set that is all CCTCCT have exactly the same IC, and the
algorithm has no reason to prefer either one. The orientation is decided by the
starting guesses.


The original version always initialized on the forward strand, and the promoter
sequences were already oriented by `get_seq()` (minus-strand genes are
reverse-complemented), so it consistently converged to AGGAGG. The alternative
initializes on a random strand, so neither orientation has a head start and
either one can win. In a test on simulated forward-strand promoters, 1 of 4
seeds returned CCTCCT with random-strand starts, while 4 of 4 returned AGGAGG
with forward-only starts. Initializing only on forward sites restores the
original orientation.


# Adressing Required Functionality
1. Our notebook (project11.ipynb) shows the output of running our program on both sequence sets. A subset of the NRF1 data was used for a variety of testing procedures (more restarts, different numbers of included sequences). Longer runs on all data were also done. The subset and complete datasets both produce the Shine-Dalgarno sequence. While this is the expected result of the first data set, it is not the NRF1 motif. This means that our program is likely still converging at a local maxima, or the data isn't being input or processed correctly. This shows our sampler could still use tweaking. 
2. Users can specify motif length in the function paramaters
3. 
4. Reported for each run of program: seed, number of iterations (sweeps), why each restart stopped (converged or max sweeps acheived), the score trajectory (ic) after each sweep in each restart, the final score (ic) from each restart, and the final best score overall
5. Our notebook (project11.ipynb) showing output for each dataset with k = 10 

# Adressing Additional Design Decisions
+ Randomness: a random seed is passed into the Gibbs sampling function once at the start. Instead of seeding a global state, this allows the user to easily and intuitively decide each time the function is run if they want to take advantage of true randomness or create a reproducible outcome each time the function is run, instead of having to mess with seperate global settings.
+ Handling both strands: every posible motif (forward and backward) for every sequence is stored in a list in kmer_lists by sequence. A random sequence from each list is selected as the start motif for each sequence. Then, for each sweep each of these sequences is held-out in a random order and updated probabilistically to one of any of its possible motifs (forward or backward). Thus, both strands are accounted for.
+ Restarts and Stopping: 3 restarts as default was choosen as a happy medium between thoroughness and efficiency. Restarts actually rarely seem to alter the outcome with the datasets used, even when given a large number when trying to find the NRF1 motif. Thus, we had no reason to increase the default. A stopping rule for each restart of ic not changing after 3 sweeps was used. Similarly, this is striking a balence between accuracy and speed. We don't want any one fluke result to stop an otherwise fruitful run. Two ic's that don't change give us confidence the result is not a fluke. Finally, a default of 250,000 max updates, which is what was previously considered an iteration in the origina Gibbs project, was used. This was enough to allow for convergence in out data while also setting a hard limit. 
+ Internal Representation for Sequences, Motif Positions, and Counts: Motif positions are stored as intergers in a list called current. Each number represents the index for a (motif, strand) tuple in its sequence's list in site_list. This int also corresponds to the index of the actual motif, stored as a string, in it's sequence's kmer_list. This parallel list strucutre allows for information about data to be stored implicitly by position. This cuts down on unnecasary storage and is also relatively intuitive. Counts are stored as numpy position matrices. This is due to the fact that we continued to use the helper functions designed to calculate pfm's and pwm's that were given in the original Gibbs project. 
+ Phase Shifts: We actually previously implemented a test for shifted alignments originally. We removed it because the shifting test rarely seemed to improve scores, and when they did the outcome ended up being the same. Also, for use on the NRF1 sequences we were trying to optimize effeciency. 

# Limitations
+ Input must be in the form of DNA sequences for program to function (ATCGN, upper/lower)
+ No pseudocount value are used. With the relatively large datasets used in this project, this was not an issue. That said, with smaller datasets this could creat potenital divide-by-zero errors.

# Successes
+ Successes for this project were in deepening and further developing understanding of a problem after not using the skill for many weeks. This was a great way for the whole group to really reflect on the things we have learned and skills we have gained throughout the course and see them applied in real time.

# Struggles

-no pseudocounts 
-nrf1 doesnt work

# Personal Reflections
## Group Leader

**Abigail Ackor**: This was a very helpful project for me to revisit skills from earlier in the semester that I didnt feel confident in at the time. I was able to use what I have learned not only about biological importance but also about writing well rounded code. Incorperating both the forward and backwards strand was something that resonated with me from HMMs and was informative to impliment in this context. 

## Other Members:
**Bessie**
 Revisiting the Gibbs Sampling algorithm helped me better understand how probabilistic methods are used to identify motifs in DNA sequences. We had previously worked on a similar project in Project 3, where some helper functions were provided. Although my group members led most of the recent implementation, I took the opportunity to study the code and understand its logic.Comparing the two implementations helped me recognize that they follow the same fundamental Gibbs Sampling principle but differ in how they update sequences and handle DNA strands. The newer version also introduces features such as multiple restarts and convergence checks to improve the search process.I found it particularly interesting that considering reverse complements can produce different motif orientations, such as AGGAGG and CCTCCT, without changing the underlying biological pattern. This showed me how implementation choices can influence algorithm outputs.
# Appendix

### Clean Slate

No code from ourselves, other students, or outside resources was used (AI?). Our own code from the original project was reviewd after the creation of out new implementation to pinpoint differences for the README write-up. 

### AI Usage 
#### Jake:
**Description**: Claude (Sonnet 5.5) was used in the completion of this project. 

**Uses**: Reviewd chats for Github branch-sync troubleshooting 

**Justification**: Helped me not waste time messing around with GitHub

### Abby:
**Description**: Claude (Opus 5.5) was used in the troubleshooting and scaling of this project.

**Uses**: Gave feedback on suggested implementation methods for new version of Gibbs sampling while still using helper functions. Ensuring correct test cases used.

**Justification**: Helped to save time on picking a direction that would be well suited for the overall goal of the model

### References
1. Anthropic. (2026). *Claude Sonnet 5.5* [Large Language Model]. https://claude.com/ 




