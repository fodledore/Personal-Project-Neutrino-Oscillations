from pathlib import Path
from .schema import NeutrinoParameters


def save_parameters(
    parameters: NeutrinoParameters,
    file_path: str | Path
) -> None:
    """
    Save params of type NeutrinoParameters in file_path
    """
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text(
        parameters.model_dump_json(indent=4),
        encoding="utf-8"
    )

def load_parameters(
    file_path: str ) -> NeutrinoParameters:
    path = Path(file_path)
    return NeutrinoParameters.model_validate_json(path.read_text(encoding="utf-8"))