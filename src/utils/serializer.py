from networkx.readwrite import json_graph
import json

def serialize_graph_to_json(G, output_path):
    """
    Serialize a NetworkX graph to a JSON file using the node-link format.
    """

    # Convert the graph into a JSON-serializable node-link structure
    data = json_graph.node_link_data(G)

    try:
        # Write the serialized graph to disk
        with open(output_path, "w") as f:
            json.dump(data, f, indent=2)

        print(f"Graph successfully serialized to {output_path}")

    except Exception as e:
        # Catch and report any error during serialization
        print(f"Error while serializing the graph: {e}")


def deserialize_json_graph(G, input_path):
    """
    Deserialize a graph from a JSON file using the node-link format.
    """

    try:
        # Open the JSON file and load its content
        with open(input_path, "r") as f:
            data = json.load(f)

        # Reconstruct the NetworkX graph from the node-link data
        G = json_graph.node_link_graph(data)

        print("Graph successfully deserialized")
        return G

    except Exception as e:
        # Catch and report any error during deserialization
        print(f"Error while deserializing the graph: {e}")
        return None
