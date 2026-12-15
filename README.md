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


Personal Reflections:

Group Leader: 
Abigail Ackor- 

I found the re

Other Members:

