"""Read the live graph using the generated Python client."""
from knowledge_sdk import ApiClient, Configuration
from knowledge_sdk.api.notes_api import NotesApi
from knowledge_sdk.api.graph_api import GraphApi


def main():
    with ApiClient(Configuration(host="http://127.0.0.1:8000")) as client:
        notes = NotesApi(client)
        graph = GraphApi(client).get_graph()
        print(f"{len(graph.nodes)} notes, {len(graph.edges)} directed links")
        for entry in notes.list_notes():
            note = notes.get_note(entry.id)
            print(f"{note.title}: {len(note.linked_notes)} outgoing, {len(note.backlinks)} backlinks")


if __name__ == "__main__":
    main()
