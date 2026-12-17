# Personal-Project-Neutrino-Oscillations
Neutrinos are probably the most interesting particles to study right now, and many of the recent Nobel Prizes in physics, including this (2026) years prize, have been awarded to neutrino research.

The project is in its very early stages of development.

### Neutrino Oscillation paramater extractor using OpenAI API with pydantic schema
The program is split into two parts:
1. extraction:
Extracts raw text from a pdf using pdf_reader.py, where the class PdfReader is used. Using OpenAI()-class with, extract parameters with a Pydantic class NeutrinoParamaters schema as text format.
Store .json in /extracted.
2. neutrino:
Contains the physical part of the project. Uses extracted neutrino oscillation parameters for simulations of different processes. For example transition probability, with or without matter effects, comparing of different detection methods (Cherenkov light, radioactivity) together with different sources (sun, reactor, neutrino beam created from proton accelerator).
