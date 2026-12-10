# %%
# Initializing
from openai import OpenAI
from schema import NeutrinoParameters
from schema import MixingAngles
from pdf_reader import read_pdf
from pathlib import Path
from pdf_reader import read_pdf

ROOT = Path(__file__).resolve().parents[2]

pdf_path = ROOT / "data" / "raw" / "neutrino_test.pdf"

client = OpenAI()

class Extractor():
    """
    Extractor class handling the extraction of parameters from pdfs run through PdfReader
    """
    def __init__(self, pdf_path, schema = NeutrinoParameters):
        self.ext = read_pdf(pdf_path)
        self.schema = schema
        self.client = OpenAI()
        self.param = None

    def extract_param(self):
        """
        Extract the parameters. Returns an object of the schema class, which inherits from BaseModel.
        """
        response = client.responses.parse(model = "gpt-5-mini",
                                     input = [{"role":"developer", "content":                
                                               "Extract neutrino oscillation parameters "
                "from the provided scientific document. "
                "Use the best-fit values for normal ordering. "
                "Do not invent missing values."
                }, {"role":"user", "content": self.ext}], text_format = self.schema)
        self.param = response.output_parsed
        
def extract_param(extracted):
    
    response = client.responses.parse(model = "gpt-5-mini",
                                     input = [{"role":"developer", "content":                
                                               "Extract neutrino oscillation parameters "
                "from the provided scientific document. "
                "Use the best-fit values for normal ordering. "
                "Do not invent missing values."
                }, {"role":"user", "content": extracted}], text_format = NeutrinoParameters)
    return response.output_parsed


extractor = Extractor(pdf_path=pdf_path)
print(extractor.ext)
# %%
# Running of model

extractor.extract_param()

# %%
#Analysis
print(extractor.param)
# %%
