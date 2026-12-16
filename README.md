BINF6250 Project 11 

Introduction:

This project is based on re-implementing the Gibbs sampler for motif discovery from Project 03, knowing what you know now. None of your previous code may be reused. Either use the files provided with Project 03 or work from a clean slate. The Gibbs sampler is used to to identify short, shared DNA motifs across a set of sequences — a common problem in molecular biology where a regulatory signal is known to exist somewhere in each sequence, but its exact position and composition aren't known in advance. Because real genomic datasets are far too large to exhaustively check every possible motif position across every sequence, we use Gibbs Sampling - a Markov Chain Monte Carlo (MCMC) approach. 

The way that this algorithm works is by starting from a random set length guess of the motif's location in each sequence. It will then iteratively refines those guesses based on a few factors, for each iteration, one sequence is removed from the analysis, a position weight matrix (PWM) is built from the remaining motif selections from every other sequence, then the ommited sequence guess is updated by scoring all possible windows against that PWM and sampling a new position probabilistically (rather than always taking the best-scoring window). This process is repeated thousands of times until the guesses converge on the sequences' shared motif, without ever searching the full solution space.



Helper Modules
These modules are provided by the course and to be remain unmodified — GibbsMotifFinder is built against their function signatures.

data_readers.py

get_fasta(file) — 
generator that lazily yields (name, sequence) tuples from a FASTA file (handles .gz compression).

get_gff(gff_file) — 
generator that lazily yields GffEntry objects (seqid, type, start, end, strand) from a GFF file (handles `.gz compression).
seq_ops.py

reverse_complement(seq) — 
returns the reverse complement of a DNA sequence string.
get_seq(seq, start, end, strand, size) — extracts the promoter region upstream of a gene, correctly handling both + and - strand genes.

motif_ops.py

build_pfm(sequences, length) — 
builds a Position Frequency Matrix (4 × length) from a list of equal-length motif strings.
build_pwm(pfm) — converts a PFM into a Position Weight Matrix using log-odds scoring against a uniform (0.25) background.

score_kmer(seq, pwm) — 
scores a single k-mer against a PWM.
pfm_ic(pfm) — computes the information content (in bits) of a PFM; used to monitor convergence of the Gibbs sampler.


Alternative Approach: Sweep-Based Gibbs Sampler

We rewrote `GibbsMotifFinder` using a different sampling strategy while keeping
all the same helper functions (`build_pfm`, `build_pwm`, `score_kmer`, `pfm_ic`,
`reverse_complement`) from the original module. 
Both versions use the same scoring and sampling rule:
each candidate window and its reverse complement are scored against a leave-one-out PWM, converted with A = 2^score, and sampled with
P = A / sum(A) using `random.choices`.

Differences between the two approaches

Original (Project 3)

One random sequence per iteration (`random.randint`), 10,000 iterations 
Motif representation 
Sites (start position + strand); each sequence's candidate k-mers are built once up front
Running PFM: subtract the left-out motif, add the new pick back
Random position, always read from the forward strand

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


Personal Reflections:

Group Leader: 
Abigail Ackor- This was a very helpful project for me to revisit skills from earlier in the semester that I didnt feel confident in at the time. I was able to use what I have learned not only about biological importance but also about writing well rounded code. Incorperating both the forward and backwards strand was something that resonated with me from HMMs and was informative to impliment in this context. 

Other Members:
##Bessie
Revisiting the Gibbs Sampling algorithm helped me better understand how probabilistic methods are used to identify motifs in DNA sequences. We had previously worked on a similar project in Project 3, where some helper functions were provided. Although my group members led most of the recent implementation, I took the opportunity to study the code and understand its logic.Comparing the two implementations helped me recognize that they follow the same fundamental Gibbs Sampling principle but differ in how they update sequences and handle DNA strands. The newer version also introduces features such as multiple restarts and convergence checks to improve the search process.I found it particularly interesting that considering reverse complements can produce different motif orientations, such as AGGAGG and CCTCCT, without changing the underlying biological pattern. This showed me how implementation choices can influence algorithm outputs.



