import re
import json

def format_output(response):
    response = response.strip()

    response = re.sub(r"^```json\s*", "", response)
    response = re.sub(r"^```\s*", "", response)
    response = re.sub(r"\s*```$", "", response)
    data = json.loads(response)

    required_keys = {"visitation_order", "distances", "final_path"}

    if not isinstance(data, dict):
        raise ValueError("Parsing error: Expected a JSON object")

    if set(data.keys()) != required_keys:
        raise ValueError("Parsing error: Incorrect keys")

    if not isinstance(data["visitation_order"], list):
        raise ValueError("Parsing error: visitation_order must be a list")

    if not isinstance(data["distances"], dict):
        raise ValueError("Parsing error: distances must be a dictionary")

    if not isinstance(data["final_path"], list):
        raise ValueError("Parsing error: final_path must be a list")

    for node in data["visitation_order"]:
        if not isinstance(node, str):
            raise ValueError("Parsing error: Invalid node type")

    for node, distance in data["distances"].items():
        if not isinstance(node, str):
            raise ValueError("Parsing error: Invalid node label")

        if type(distance) != int and distance != "inf":
            raise ValueError("Parsing error: Invalid distance type")

    for node, distance in data["distances"].items():
            if distance != "inf":
                if distance < 0:
                    raise ValueError("Parsing error: Invalid distance type")

    for node in data["final_path"]:
        if not isinstance(node, str):
            raise ValueError("Parsing error: Invalid path node type")

    if not set(data["final_path"]).issubset(data["visitation_order"]):
        raise ValueError("Parsing error: Not all nodes visited in final path")

    if not set(data["visitation_order"]).issubset(data["distances"].keys()):
        raise ValueError("Parsing error: Visited nodes not present in graph")

    if len(data["visitation_order"]) != len(set(data["visitation_order"])):
        raise ValueError("Parsing error: Duplicate nodes in visitation order")

    if any(data["distances"][node] == "inf" for node in data["final_path"]):
        raise ValueError("Parsing error: Final path contains unreachable nodes")

    return data
