# Which tracking methods maintain cell identities through segmentation errors and cell division?

## Findings

“Balanced average Hausdorff distance is more suitable for rankings and quality assessment of segmentations than average Hausdorff distance.” [W3125779006](https://openalex.org/W3125779006)

“With this new method, we were able to perform a hybrid error correction of the nanopore reads using complementary MiSeq data and produce a de novo assembly that is highly contiguous and accurate: The contig N50 length is more than ten times greater than an Illumina-only assembly (678 kb versus 59.9 kbp) and has >99.88% consensus identity when compared to the reference.” [W2189047836](https://openalex.org/W2189047836)

## Research directions

Compare Balanced average Hausdorff distance with Average Hausdorff distance, measuring Quality assessment of segmentations and ranking performance. [W3125779006](https://openalex.org/W3125779006)

Compare IsONcorrect with Existing packages, measuring Correcting reads at low sequencing depths. [W3119188679](https://openalex.org/W3119188679)

## Open questions

- What is the impact of using Oxford Nanopore sequencing with hybrid error correction on the accuracy of de novo assembly compared to Illumina-only assemblies?
- How does the balanced average Hausdorff distance method compare to other segmentation performance assessment methods in terms of error detection and ranking accuracy?

## Source excerpts

**1. [On the usage of average Hausdorff distance for segmentation performance assessment: hidden error when used for ranking](https://openalex.org/W3125779006)**

> Balanced average Hausdorff distance is more suitable for rankings and quality assessment of segmentations than average Hausdorff distance.

**2. [On the usage of average Hausdorff distance for segmentation performance assessment: hidden error when used for ranking](https://openalex.org/W3125779006)**

> We identified, however, ranking errors of average Hausdorff distance making it less suitable for applications in segmentation performance assessment.

**3. [Oxford Nanopore sequencing, hybrid error correction, and de novo assembly of a eukaryotic genome](https://openalex.org/W2189047836)**

> To make use of these data, we developed a novel open-source hybrid error correction algorithm Nanocorr specifically for Oxford Nanopore reads, because existing packages were incapable of assembling the long read lengths (5-50 kbp) at such high error rates (between ∼5% and 40% error).

**4. [Oxford Nanopore sequencing, hybrid error correction, and de novo assembly of a eukaryotic genome](https://openalex.org/W2189047836)**

> With this new method, we were able to perform a hybrid error correction of the nanopore reads using complementary MiSeq data and produce a de novo assembly that is highly contiguous and accurate: The contig N50 length is more than ten times greater than an Illumina-only assembly (678 kb versus 59.9 kbp) and has >99.88% consensus identity when compared to the reference.

**5. [Error correction enables use of Oxford Nanopore technology for reference-free transcriptome analysis](https://openalex.org/W3119188679)**

> IsONcorrect is able to jointly use all isoforms from a gene during error correction, thereby allowing it to correct reads at low sequencing depths.
