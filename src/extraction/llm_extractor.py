# %%
# Initializing
from openai import OpenAI
from schema import NeutrinoParameters
from schema import MixingAngles
from pdf_reader import read_pdf
from pathlib import Path
from pdf_reader import read_pdf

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
        response = self.client.responses.parse(model = "gpt-5-mini",
                                     input = [{"role":"developer", "content":                
                                               "Extract neutrino oscillation parameters "
                "from the provided scientific document. "
                "Use the best-fit values for normal ordering. "
                "Do not invent missing values."
                }, {"role":"user", "content": self.ext}], text_format = self.schema)
        self.param = response.output_parsed
# %%
# Running of model

# %%
#Analysis
# %%
