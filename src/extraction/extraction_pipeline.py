# %%
from llm_extractor import Extractor
from storage import save_parameters
from storage import load_parameters
from pathlib import Path
# %%
print(Path.cwd())

# %%

pdf_path = "../../data/raw/nufit61.pdf"
extract = Extractor(pdf_path = pdf_path)
extract.extract_param()

# %%
save_parameters(extract.param, "../../data/extracted/neutrino_test.json")
# %%
print(load_parameters("../../data/extracted/neutrino_test.json"))
print(extract.ext)
# %%
