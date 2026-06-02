import pandas as pd

def get_candidate_targets():
    """
    Returns a list of candidate biosensor targets with their initial metadata.
    """
    targets = [
        {
            "Target_ID": "T001", "Target_Name": "Esterases", "Category": "Enzymes", 
            "Pathway": "Lipid metabolism", "Associated_Organism": "Salmonella spp.",
            "Evidence_Source": "Literature, UniProt", "Detection_Methods": "Fluorogenic, Chromogenic",
            "Notes": "Non-specific esterases are widely used in detection but lack some specificity.",
            "Biological_role": "Hydrolysis of ester bonds", "Relevance_to_Salmonella": "High (common marker)",
            "Relevance_to_food_spoilage": "Moderate", "Relevance_to_foodborne_disease": "High",
            "Biosensor_compatibility": "Excellent, well-established substrates available",
            "Specificity": 18, "Spec_Justification": "Found in other Enterobacteriaceae",
            "Detectability": 25, "Det_Justification": "Easily detected with FDA or other fluorogenic substrates",
            "Food_Relevance": 18, "Food_Justification": "Highly relevant for detecting contamination on surfaces",
            "Signal_Generation": 20, "Signal_Justification": "Excellent enzymatic cleavage generation",
            "Literature_Support": 10, "Lit_Justification": "Hundreds of papers support esterase-based detection"
        },
        {
            "Target_ID": "T002", "Target_Name": "alpha-Galactosidase", "Category": "Enzymes",
            "Pathway": "Galactose metabolism", "Associated_Organism": "Salmonella spp.",
            "Evidence_Source": "KEGG, Literature", "Detection_Methods": "Chromogenic (X-alpha-Gal)",
            "Notes": "Classic marker used in specific selective media.",
            "Biological_role": "Cleavage of terminal alpha-galactosyl moieties", "Relevance_to_Salmonella": "High",
            "Relevance_to_food_spoilage": "Low", "Relevance_to_foodborne_disease": "High",
            "Biosensor_compatibility": "High, specific substrates exist",
            "Specificity": 22, "Spec_Justification": "Provides good differentiation from some other coliforms",
            "Detectability": 24, "Det_Justification": "Chromogenic and fluorogenic substrates widely available",
            "Food_Relevance": 19, "Food_Justification": "Key marker in food testing standards",
            "Signal_Generation": 19, "Signal_Justification": "Strong signal upon cleavage",
            "Literature_Support": 9, "Lit_Justification": "Well-documented in standard media formulations"
        },
        {
            "Target_ID": "T003", "Target_Name": "PYRase", "Category": "Enzymes",
            "Pathway": "Amino acid metabolism", "Associated_Organism": "Salmonella spp.",
            "Evidence_Source": "Literature", "Detection_Methods": "Fluorogenic",
            "Notes": "Pyrrolidonyl arylamidase activity.",
            "Biological_role": "Peptide cleavage", "Relevance_to_Salmonella": "High",
            "Relevance_to_food_spoilage": "Low", "Relevance_to_foodborne_disease": "High",
            "Biosensor_compatibility": "High",
            "Specificity": 20, "Spec_Justification": "Present in Salmonella, but also in some other taxa",
            "Detectability": 23, "Det_Justification": "Fluorogenic substrates exist",
            "Food_Relevance": 17, "Food_Justification": "Good for rapid testing",
            "Signal_Generation": 18, "Signal_Justification": "Enzymatic cleavage produces distinct fluorescence",
            "Literature_Support": 8, "Lit_Justification": "Several recent papers on PYRase biosensors"
        },
        {
            "Target_ID": "T004", "Target_Name": "Anthranilic acid", "Category": "Metabolites",
            "Pathway": "Tryptophan biosynthesis", "Associated_Organism": "Salmonella spp.",
            "Evidence_Source": "HMDB, Literature", "Detection_Methods": "Electrochemical, Spectrophotometric",
            "Notes": "Intermediate in tryptophan synthesis.",
            "Biological_role": "Metabolic intermediate", "Relevance_to_Salmonella": "Moderate",
            "Relevance_to_food_spoilage": "Moderate", "Relevance_to_foodborne_disease": "Moderate",
            "Biosensor_compatibility": "Moderate",
            "Specificity": 15, "Spec_Justification": "Common intermediate, though profiles may vary",
            "Detectability": 18, "Det_Justification": "Requires specific electrochemical setups",
            "Food_Relevance": 15, "Food_Justification": "Can indicate bacterial growth in food matrices",
            "Signal_Generation": 14, "Signal_Justification": "Oxidation peaks can be measured",
            "Literature_Support": 6, "Lit_Justification": "Emerging evidence in metabolomics studies"
        },
        {
            "Target_ID": "T005", "Target_Name": "Pyroglutamic acid", "Category": "Metabolites",
            "Pathway": "Glutathione metabolism", "Associated_Organism": "Bacteria",
            "Evidence_Source": "Literature", "Detection_Methods": "LC-MS, Electrochemical",
            "Notes": "",
            "Biological_role": "Metabolite", "Relevance_to_Salmonella": "Moderate",
            "Relevance_to_food_spoilage": "Moderate", "Relevance_to_foodborne_disease": "Moderate",
            "Biosensor_compatibility": "Moderate",
            "Specificity": 12, "Spec_Justification": "Ubiquitous metabolite",
            "Detectability": 15, "Det_Justification": "Hard to detect specifically without separation",
            "Food_Relevance": 14, "Food_Justification": "Changes during spoilage",
            "Signal_Generation": 12, "Signal_Justification": "Lacks specific chromogenic reactions",
            "Literature_Support": 5, "Lit_Justification": "Some metabolomic reports"
        },
        {
            "Target_ID": "T006", "Target_Name": "Proline", "Category": "Metabolites",
            "Pathway": "Arginine and proline metabolism", "Associated_Organism": "Bacteria",
            "Evidence_Source": "KEGG", "Detection_Methods": "Spectrophotometric",
            "Notes": "Osmoprotectant.",
            "Biological_role": "Amino acid, stress response", "Relevance_to_Salmonella": "Low to Moderate",
            "Relevance_to_food_spoilage": "Moderate", "Relevance_to_foodborne_disease": "Low",
            "Biosensor_compatibility": "Low",
            "Specificity": 10, "Spec_Justification": "Very common amino acid",
            "Detectability": 16, "Det_Justification": "Ninhydrin or similar general assays",
            "Food_Relevance": 12, "Food_Justification": "General marker of proteolysis",
            "Signal_Generation": 12, "Signal_Justification": "General amino acid reactions only",
            "Literature_Support": 6, "Lit_Justification": "Well known but rarely used as specific marker"
        },
        {
            "Target_ID": "T007", "Target_Name": "Arginine", "Category": "Metabolites",
            "Pathway": "Arginine biosynthesis", "Associated_Organism": "Bacteria",
            "Evidence_Source": "KEGG", "Detection_Methods": "Electrochemical",
            "Notes": "",
            "Biological_role": "Amino acid", "Relevance_to_Salmonella": "Moderate",
            "Relevance_to_food_spoilage": "Moderate", "Relevance_to_foodborne_disease": "Low",
            "Biosensor_compatibility": "Moderate",
            "Specificity": 12, "Spec_Justification": "Common across many species",
            "Detectability": 18, "Det_Justification": "Enzymatic biosensors (arginase) exist",
            "Food_Relevance": 14, "Food_Justification": "Changes during meat spoilage",
            "Signal_Generation": 15, "Signal_Justification": "Secondary enzymatic detection possible",
            "Literature_Support": 7, "Lit_Justification": "Studied in meat spoilage contexts"
        },
        {
            "Target_ID": "T008", "Target_Name": "Phosphocholine", "Category": "Metabolites",
            "Pathway": "Glycerophospholipid metabolism", "Associated_Organism": "Bacteria/Host",
            "Evidence_Source": "HMDB", "Detection_Methods": "Spectrophotometric",
            "Notes": "",
            "Biological_role": "Membrane component", "Relevance_to_Salmonella": "Moderate",
            "Relevance_to_food_spoilage": "Moderate", "Relevance_to_foodborne_disease": "Moderate",
            "Biosensor_compatibility": "Moderate",
            "Specificity": 14, "Spec_Justification": "Associated with membrane degradation",
            "Detectability": 16, "Det_Justification": "Requires coupled enzyme assays",
            "Food_Relevance": 15, "Food_Justification": "Related to lipid oxidation/spoilage",
            "Signal_Generation": 14, "Signal_Justification": "Coupled assays can generate color",
            "Literature_Support": 5, "Lit_Justification": "Limited direct biosensor applications"
        },
        {
            "Target_ID": "T009", "Target_Name": "Curli-associated systems", "Category": "Biofilm Markers",
            "Pathway": "Biofilm formation", "Associated_Organism": "Salmonella spp.",
            "Evidence_Source": "Literature", "Detection_Methods": "Optical, Electrochemical",
            "Notes": "Amyloid fibers involved in attachment.",
            "Biological_role": "Adhesion and biofilm structural integrity", "Relevance_to_Salmonella": "High",
            "Relevance_to_food_spoilage": "High (surface persistence)", "Relevance_to_foodborne_disease": "High",
            "Biosensor_compatibility": "Good, using specific aptamers or antibodies",
            "Specificity": 21, "Spec_Justification": "Curli are characteristic of Enterobacteriaceae biofilms",
            "Detectability": 20, "Det_Justification": "Can be labeled with specific dyes (Congo Red) or antibodies",
            "Food_Relevance": 19, "Food_Justification": "Critical for survival on food processing surfaces",
            "Signal_Generation": 16, "Signal_Justification": "Binding events can be transduced electrochemically",
            "Literature_Support": 9, "Lit_Justification": "Extensive literature on Curli in Salmonella"
        },
        {
            "Target_ID": "T010", "Target_Name": "EPS-associated systems", "Category": "Biofilm Markers",
            "Pathway": "Exopolysaccharide synthesis", "Associated_Organism": "Salmonella spp.",
            "Evidence_Source": "Literature", "Detection_Methods": "Optical, Gravimetric",
            "Notes": "",
            "Biological_role": "Biofilm matrix", "Relevance_to_Salmonella": "Moderate",
            "Relevance_to_food_spoilage": "High", "Relevance_to_foodborne_disease": "Moderate",
            "Biosensor_compatibility": "Moderate",
            "Specificity": 15, "Spec_Justification": "EPS composition varies, not highly specific",
            "Detectability": 16, "Det_Justification": "Lectins can be used for binding",
            "Food_Relevance": 18, "Food_Justification": "Major factor in food processing plant fouling",
            "Signal_Generation": 14, "Signal_Justification": "QCM or SPR can detect mass changes",
            "Literature_Support": 8, "Lit_Justification": "Well-studied in biofilm contexts"
        },
        {
            "Target_ID": "T011", "Target_Name": "Cellulose biosynthesis pathways", "Category": "Biofilm Markers",
            "Pathway": "Biofilm formation", "Associated_Organism": "Salmonella spp.",
            "Evidence_Source": "BioCyc", "Detection_Methods": "Optical",
            "Notes": "",
            "Biological_role": "Structural component of biofilm", "Relevance_to_Salmonella": "High",
            "Relevance_to_food_spoilage": "High", "Relevance_to_foodborne_disease": "Moderate",
            "Biosensor_compatibility": "Moderate",
            "Specificity": 14, "Spec_Justification": "Many organisms produce cellulose",
            "Detectability": 17, "Det_Justification": "Calcofluor white binding",
            "Food_Relevance": 17, "Food_Justification": "Survival on produce and surfaces",
            "Signal_Generation": 15, "Signal_Justification": "Fluorescence upon dye binding",
            "Literature_Support": 8, "Lit_Justification": "Key component of rdar morphotype"
        },
        {
            "Target_ID": "T012", "Target_Name": "Biofilm regulatory pathways (CsgD)", "Category": "Biofilm Markers",
            "Pathway": "Regulation", "Associated_Organism": "Salmonella spp.",
            "Evidence_Source": "Literature", "Detection_Methods": "Molecular",
            "Notes": "Master regulator.",
            "Biological_role": "Transcriptional regulation", "Relevance_to_Salmonella": "High",
            "Relevance_to_food_spoilage": "Moderate", "Relevance_to_foodborne_disease": "High",
            "Biosensor_compatibility": "Low",
            "Specificity": 23, "Spec_Justification": "Specific genetic/protein marker",
            "Detectability": 14, "Det_Justification": "Intracellular, hard to detect without lysis",
            "Food_Relevance": 16, "Food_Justification": "Controls persistence",
            "Signal_Generation": 12, "Signal_Justification": "Requires complex lysis and sensing",
            "Literature_Support": 8, "Lit_Justification": "Highly characterized genetically"
        },
        {
            "Target_ID": "T013", "Target_Name": "Putrescine", "Category": "Spoilage Indicators",
            "Pathway": "Arginine and proline metabolism", "Associated_Organism": "Many bacteria",
            "Evidence_Source": "Literature", "Detection_Methods": "Electrochemical, Fluorogenic",
            "Notes": "Biogenic amine.",
            "Biological_role": "Decarboxylation product", "Relevance_to_Salmonella": "Moderate",
            "Relevance_to_food_spoilage": "High", "Relevance_to_foodborne_disease": "Low",
            "Biosensor_compatibility": "High",
            "Specificity": 12, "Spec_Justification": "Produced by many spoilage organisms",
            "Detectability": 22, "Det_Justification": "Enzymatic (diamine oxidase) biosensors work well",
            "Food_Relevance": 20, "Food_Justification": "Classic indicator of meat spoilage",
            "Signal_Generation": 18, "Signal_Justification": "Enzymatic oxidation yields H2O2 for detection",
            "Literature_Support": 10, "Lit_Justification": "Extensive literature as a spoilage index"
        },
        {
            "Target_ID": "T014", "Target_Name": "Cadaverine", "Category": "Spoilage Indicators",
            "Pathway": "Lysine degradation", "Associated_Organism": "Many bacteria",
            "Evidence_Source": "Literature", "Detection_Methods": "Electrochemical",
            "Notes": "Biogenic amine.",
            "Biological_role": "Decarboxylation product", "Relevance_to_Salmonella": "Moderate",
            "Relevance_to_food_spoilage": "High", "Relevance_to_foodborne_disease": "Low",
            "Biosensor_compatibility": "High",
            "Specificity": 13, "Spec_Justification": "Produced by Enterobacteriaceae heavily during spoilage",
            "Detectability": 22, "Det_Justification": "Diamine oxidase biosensors",
            "Food_Relevance": 20, "Food_Justification": "Standard spoilage marker",
            "Signal_Generation": 18, "Signal_Justification": "H2O2 generated can be measured electrochemically",
            "Literature_Support": 10, "Lit_Justification": "Very well documented"
        },
        {
            "Target_ID": "T015", "Target_Name": "Hydrogen sulfide", "Category": "Spoilage Indicators",
            "Pathway": "Sulfur metabolism", "Associated_Organism": "Salmonella spp.",
            "Evidence_Source": "Literature", "Detection_Methods": "Colorimetric, Electrochemical",
            "Notes": "Classic Salmonella test (TSI agar).",
            "Biological_role": "Thiosulfate reduction", "Relevance_to_Salmonella": "High",
            "Relevance_to_food_spoilage": "High", "Relevance_to_foodborne_disease": "Moderate",
            "Biosensor_compatibility": "High",
            "Specificity": 19, "Spec_Justification": "Key diagnostic feature for Salmonella",
            "Detectability": 24, "Det_Justification": "Readily reacts with iron to form black precipitate, or electrochemical",
            "Food_Relevance": 19, "Food_Justification": "Indicates putrefaction and specific pathogens",
            "Signal_Generation": 20, "Signal_Justification": "Strong colorimetric and electrochemical signals",
            "Literature_Support": 10, "Lit_Justification": "Basis of traditional microbiological assays"
        },
        {
            "Target_ID": "T016", "Target_Name": "Tetrathionate reductase", "Category": "Enzymes",
            "Pathway": "Energy metabolism", "Associated_Organism": "Salmonella spp.",
            "Evidence_Source": "KEGG", "Detection_Methods": "Electrochemical",
            "Notes": "Used in enrichment broths.",
            "Biological_role": "Anaerobic respiration", "Relevance_to_Salmonella": "High",
            "Relevance_to_food_spoilage": "Low", "Relevance_to_foodborne_disease": "High",
            "Biosensor_compatibility": "Moderate",
            "Specificity": 23, "Spec_Justification": "Highly specific to Salmonella in gut/food environments",
            "Detectability": 19, "Det_Justification": "Electrochemical reduction can be measured",
            "Food_Relevance": 18, "Food_Justification": "Basis for selective enrichment",
            "Signal_Generation": 17, "Signal_Justification": "Electron transfer can be coupled to electrodes",
            "Literature_Support": 9, "Lit_Justification": "Well known in pathogenesis and microbiology"
        },
        {
            "Target_ID": "T017", "Target_Name": "Ethanolamine utilization enzymes", "Category": "Enzymes",
            "Pathway": "Ethanolamine degradation", "Associated_Organism": "Salmonella spp.",
            "Evidence_Source": "Literature", "Detection_Methods": "Molecular",
            "Notes": "Gives growth advantage.",
            "Biological_role": "Carbon/nitrogen source utilization", "Relevance_to_Salmonella": "High",
            "Relevance_to_food_spoilage": "Moderate", "Relevance_to_foodborne_disease": "High",
            "Biosensor_compatibility": "Moderate",
            "Specificity": 21, "Spec_Justification": "Specific operon strongly linked to Salmonella success",
            "Detectability": 16, "Det_Justification": "Difficult to assay directly without cell lysis",
            "Food_Relevance": 16, "Food_Justification": "Important in specific food matrices like processed meats",
            "Signal_Generation": 14, "Signal_Justification": "Coupled assays are complex",
            "Literature_Support": 8, "Lit_Justification": "Strong recent literature focus"
        }
    ]
    return targets

def save_candidate_targets(targets, output_path="candidate_targets.csv"):
    df = pd.DataFrame(targets)
    cand_cols = ["Target_ID", "Target_Name", "Category", "Pathway", "Associated_Organism", "Evidence_Source", "Detection_Methods", "Notes"]
    df[cand_cols].to_csv(output_path, index=False)
    
    prof_cols = ["Target_ID", "Target_Name", "Biological_role", "Pathway", "Relevance_to_Salmonella", "Relevance_to_food_spoilage", "Relevance_to_foodborne_disease", "Detection_Methods", "Biosensor_compatibility"]
    df[prof_cols].to_csv("target_profiles.csv", index=False)
    return df
