import pandas as pd

def get_data_sources():
    """
    Returns a list of metadata for the biological databases and literature 
    sources used in the framework.
    """
    sources_data = [
        {"source_title": "KEGG Database", "URL": "https://www.kegg.jp/", "DOI": "", "publication_year": 2024, "source_type": "Database", "short_annotation": "Metabolic pathways and enzyme mapping"},
        {"source_title": "BioCyc Database", "URL": "https://biocyc.org/", "DOI": "", "publication_year": 2024, "source_type": "Database", "short_annotation": "Pathway/genome database collection"},
        {"source_title": "MetaCyc", "URL": "https://metacyc.org/", "DOI": "", "publication_year": 2024, "source_type": "Database", "short_annotation": "Metabolic pathways from all domains of life"},
        {"source_title": "UniProt", "URL": "https://www.uniprot.org/", "DOI": "", "publication_year": 2024, "source_type": "Database", "short_annotation": "Protein sequence and functional information"},
        {"source_title": "HMDB", "URL": "https://hmdb.ca/", "DOI": "", "publication_year": 2022, "source_type": "Database", "short_annotation": "Human metabolome database (used for cross-referencing)"},
        {"source_title": "Salmonella biomarkers for food safety", "URL": "", "DOI": "10.1016/j.foodcont.2021.108420", "publication_year": 2021, "source_type": "Literature", "short_annotation": "Review on biomarkers for rapid detection of Salmonella"},
        {"source_title": "Volatile organic compounds of food spoilage", "URL": "", "DOI": "10.1016/j.ijfoodmicro.2018.05.023", "publication_year": 2018, "source_type": "Literature", "short_annotation": "VOCs indicative of spoilage in meat systems"},
    ]
    return sources_data

def save_sources_catalog(sources, output_path="sources_catalog.csv"):
    df = pd.DataFrame(sources)
    df.to_csv(output_path, index=False)
    return df
