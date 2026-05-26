import json

from terra.culture_fit.country_data import types
from terra.resource_utils import get_data_file_path


def load_country_data() -> types.JSONType:
    path = get_data_file_path("culture_dimensions.json")
    with open(path, "r") as f:
        return json.load(f)


if __name__ == "__main__":
    import pprint

    pprint.pprint(load_country_data())
