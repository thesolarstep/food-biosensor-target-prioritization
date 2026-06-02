# Framework for Identification of Biosensor Targets in Food Contamination Monitoring

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## Overview
This repository provides a computational framework for the systematic identification, evaluation, and prioritization of biological targets for rapid biosensor development in food safety monitoring. By leveraging data from major biological databases and literature, the framework ranks candidates based on their suitability for biosensing in complex food matrices.

### Research Question
"Which biologically meaningful contamination-associated pathways offer the greatest potential for rapid biosensor development in food systems?"

## Objectives
1.  **Systematize Target Discovery:** Move from ad-hoc biomarker selection to a data-driven prioritization framework.
2.  **Evaluate Biosensor Compatibility:** Score candidates based on their inherent detectability and signal generation potential.
3.  **Identify High-Impact Candidates:** Rank targets that offer the best balance of specificity and practical sensor feasibility.

## Computational Workflow
The pipeline consists of five major stages:

**Database Mining**  
$\downarrow$  
**Target Extraction**  
$\downarrow$  
**Scoring Framework**  
$\downarrow$  
**Candidate Ranking**  
$\downarrow$  
**Biosensor Target Selection**

## Candidate Categories
Targets are classified into four primary domains:
*   **Enzymatic Activity:** (e.g., Esterases, $\alpha$-Galactosidase)
*   **Adaptation Metabolites:** (e.g., Biogenic amines, metabolic intermediates)
*   **Biofilm Markers:** (e.g., Curli-associated systems)
*   **Spoilage Indicators:** (e.g., Hydrogen sulfide, biogenic amines)

## Scoring Criteria
Each candidate is evaluated out of 100 points:

| Criterion | Weight | Description |
| :--- | :---: | :--- |
| **Specificity** | 25 | Uniqueness to the target pathogen or contamination event. |
| **Detectability** | 25 | Ease of measurement using sensing modalities. |
| **Food Relevance** | 20 | Practical importance in food matrices and safety standards. |
| **Signal Generation Potential** | 20 | Likelihood of producing a robust, measurable signal. |
| **Literature Support** | 10 | Volume of published evidence backing the target. |

## Repository Structure
Please refer to [docs/repository_structure.md](docs/repository_structure.md) for a detailed overview of the folder organization.

## Installation
```bash
# Clone the repository
git clone https://github.com/thesolarstep/food-biosensor-target-prioritization.git
cd food-biosensor-target-prioritization

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

# Install dependencies
pip install -r requirements.txt
```

## Usage
To run the prioritization pipeline:
```bash
python src/main.py
```

## Expected Outputs
The framework generates:
*   `candidate_targets.csv`: Summary of all extracted candidates.
*   `target_scoring.csv`: Detailed scores and justifications.
*   `ranked_targets.csv`: Final prioritized list.
*   `plots/`: Visualizations of results (ranked bar plots, radar plots, etc.).

*Note: Generated outputs are ignored by git to maintain a clean repository.*

## Project Limitations
*   Computational rankings are theoretical and require experimental validation.
*   Scoring may be influenced by existing literature bias.
*   Matrix-specific effects are not fully modeled.

## Citation
If you use this framework in your research, please cite it as:
> KADAM ADITYA ANIL. (2026). Framework for Identification of Biosensor Targets in Food Contamination Monitoring. GitHub. https://github.com/kadam-aditya/biosensor-target-prioritization

## Author
**KADAM ADITYA ANIL**  
M.Sc. Microbiology  
ORCID: [0000-0001-9585-8955](https://orcid.org/0000-0001-9585-8955)

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
