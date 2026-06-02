# Pipeline Overview

The computational pipeline follows a sequential workflow to prioritize biosensor targets.

```mermaid
graph TD
    A[Database Mining] --> B[Target Extraction]
    B --> C[Candidate Categorization]
    C --> D[Scoring Framework]
    D --> E[Weighted Ranking]
    E --> F[Biosensor Target Selection]
```

## Workflow Stages

1.  **Database Mining:** Systematic search and extraction of metabolic and protein data from biological databases (KEGG, BioCyc, etc.).
2.  **Target Extraction:** Identification of specific biological molecules (enzymes, metabolites) associated with contamination.
3.  **Candidate Categorization:** Grouping targets into functional categories (e.g., Enzymes, Spoilage Indicators).
4.  **Scoring Framework:** Application of weighted scoring criteria (Specificity, Detectability, etc.) to each candidate.
5.  **Weighted Ranking:** Sorting candidates based on their total cumulative scores.
6.  **Biosensor Target Selection:** Identification of the highest-potential targets for experimental validation and sensor development.
