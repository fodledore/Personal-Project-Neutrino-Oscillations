# %%
# Initializing
from openai import OpenAI
from schema import NeutrinoParameters
from schema import MixingAngles
from pdf_reader import read_pdf
from pathlib import Path

pdf_path = "../../data/raw/neutrino_test.pdf"
print(Path.cwd())

class Extractor():
    """
    Extractor class handling the extraction of parameters from pdfs run through PdfReader
    """
    def __init__(self, pdf_path, schema = NeutrinoParameters):
        self.ext = read_pdf(pdf_path)
        self.schema = schema
        self.client = OpenAI()
        self.param = None
        self.pdf_path = pdf_path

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

    def save_parameters(self) -> None:
        """
        Save params of type NeutrinoParameters in file_path
        """
        if self.param is None:
            print("Extract parameters first.")
        else:
            path = Path(self.pdf_path)
            path.parent.mkdir(parents=True, exist_ok=True)

            path.write_text(
                self.param.model_dump_json(indent=4),
                encoding="utf-8"
            )
        
    def load_parameters(self) -> NeutrinoParameters:
        path = Path(self.pdf_path)
        return NeutrinoParameters.model_validate_json(path.read_text(encoding="utf-8"))

# %%
# Running of model

# %%
#Analysis
# %%
