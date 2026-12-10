# Personal-Project-Neutrino-Oscillations

See the pdf Neutrino Oscillations for a background on the physical parts of the projects.

# OBSERVE:
The project is in its very early stages of development. I have a good grasp of the neutrino-part, but am taking my time creating and understanding the extraction part. 

### Neutrino Oscillation paramater extractor using OpenAI API with pydantic schema
The program is split into two parts:
1. extraction:
Extracts raw text from a pdf using pdf_reader.py, where the class PdfReader is used. This text is then parsed into 
2. neutrino:
Contains the physical part of the project. Uses extracted neutrino oscillation parameters for simlations of different processes. For example transition probability, with or without matter effects, comparing of different detection methods (Cherenkov light, radioactivity) together with different sources (sun, reactor, neutrino beam created from proton accelerator). 
