# Threadnote

**A personal knowledge graph for Markdown notes.** Write `[[Serendipity]]` while an idea is still taking shape. When you give it a note of its own, Threadnote connects the two and shows you where the idea first appeared.

[Quick start](#quick-start) · [Two-minute demo](#two-minute-demo) · [Architecture](#architecture) · [API](#api) · [Tests and SDK](#tests-and-sdk)

## How to read the graph

Follow an arrow to see what a note **links to**. Follow it backward to see a **backlink**. Here’s the example notebook after you create *Serendipity* and add one manual link.

```mermaid
flowchart LR
    Q("Open questions") -->|Resolved automatically| T("Serendipity")
    F("Field notebook") --> L("Learning loops")
    F --> G("Garden paths")
    L --> S("Small experiments")
    G --> S
    S --> F
    F -->|Manual link| T
    classDef paper fill:#eff4e9,stroke:#40766b,color:#183d34
    classDef focus fill:#ffebcd,stroke:#b85d32,color:#68301a,stroke-width:2px
    class F,L,G,S,Q paper
    class T focus
```

**Why does Serendipity have two backlinks?** Both *Open questions* and *Field notebook* point to it. Open *Serendipity* and you can return to either source, even if its own body is empty.

<details>
<summary><strong>See the notebook interface</strong> · Search, tags, outgoing links and backlinks</summary>

![Field notebook showing two outgoing links and a backlink from Small experiments before the demo](docs/notebook.png)

</details>

## Quick start

Use Windows Command Prompt with Git, Python 3.12–3.14 and Node.js 22.12+ with npm. The first setup downloads dependencies.

```bat
git clone https://github.com/dev11062004/ThreadNote.git
cd ThreadNote
setupdev.bat
runapplication.bat
```

Already downloaded the ZIP? Extract it, open Command Prompt in the project folder and run the last two commands.

**[Open Threadnote](http://127.0.0.1:5173)** · [Swagger UI](http://127.0.0.1:8000/docs) · [Live graph JSON](http://127.0.0.1:8000/graph/)

Setup installs the generated SDK and frontend packages, applies migrations and adds five examples to an empty notebook. Existing notes survive repeat setup. For later sessions, run `runapplication.bat` alone. Close both server windows to stop.

## Two-minute demo

Start with the five sample notes. These steps recreate the diagram above.

| Step | Try it | What to look for |
| --- | --- | --- |
| 1 · Find a reference | Open **Open questions**. | The body mentions `[[Serendipity]]`. **Waiting for a note** offers to create it. |
| 2 · Create the note | Select **Create “Serendipity”**, enter *A discovery made by chance*, add `#Learning` and save. | **Open questions** appears under **Backlinks**. Follow it to see the original reference turn into a clickable link. |
| 3 · Add a second source | Open **Field notebook**, choose **Serendipity** under **Link this note to**, then select **Add link**. | **Connection map** now shows six notes and seven arrows. Select **Serendipity** to see both backlinks. |
| 4 · Find it again | Filter by **learning** and search for `chance`. | The index narrows to **Serendipity**. The tag matches despite the capital letter and leading hash. |

Open a second tab before saving a note or adding a link to see both tabs update together.

## Architecture

```mermaid
flowchart LR
    UI["React notebook"] -->|Axios| API["FastAPI"]
    SDK["Python SDK"] -->|HTTP| API
    API -->|SQL| DB[("SQLite")]
    API -.->|Exports| SPEC["OpenAPI schema"]
    SPEC -.->|OpenAPI Generator CLI| SDK
```

Solid arrows show runtime requests. The dotted path shows how to rebuild the Python client from the same API contract that powers Swagger UI.

| Where to look | Design decision |
| --- | --- |
| [React interface](frontend/src/main.jsx) · [Cytoscape map](frontend/src/Map.jsx) | The reader and map use the same API. Select a node to open the note, or follow its links in the reader. Vite proxies `/api` to FastAPI. |
| [FastAPI routes](backend/main.py) · [Request and response models](backend/models.py) | Pydantic validates input. A single write transaction creates the note, assigns tags, adds outgoing links and resolves earlier references. |
| [SQLite migration](migrations/versions/001_notes.py) | Each directed link occupies one row. An index on the destination speeds up backlink queries. A unique pair and a self-link check enforce the rules in SQLite. |
| [Seed data](seed_data.sql) · [Database connection](backend/db.py) | The working file is `threadnote.db`. Set `THREADNOTE_DB` to choose another path. The repository also includes a populated `sample.db`. |

### What happens when the destination is missing?

When **Open questions** mentions **Serendipity**, the API stores the source ID and normalized title in `pending_links`. Creating **Serendipity** looks up that title in an index, inserts the matching edges and clears the waiting entries in the same transaction. This avoids rereading every note body on each save.

Repeated mentions produce one edge. Two different notes can point to each other, and longer cycles are valid. The [backend tests](tests/test_notebook.py) also exercise two notes created concurrently that reference each other.

## API

Explore the [OpenAPI schema](openapi.json) or try a request in [Swagger UI](http://127.0.0.1:8000/docs) while the server is running.

| Request | Result |
| --- | --- |
| `POST /notes/` | Create a note with `{"title":"First idea","content":"See [[Second idea]].","tags":["Learning"]}`. Returns HTTP 201. |
| `GET /notes/?tag=learning&keyword=idea` | Combine an exact normalized tag with a literal substring in the title or body. Both filters are optional. |
| `GET /notes/{note_id}` | Read the body, tags, outgoing links, backlinks and unresolved titles. |
| `PATCH /notes/{note_id}/link` | Add a directed link with `{"target_id":2}`. |
| `GET /tags/?prefix=le` | Get tag suggestions such as `learning`. |
| `GET /graph/` | Fetch all nodes and directed edges, including isolated notes. |

Titles and tags use Unicode normalization, case folding and consistent spacing. Tags also drop leading hash signs. Missing notes return **404**, duplicate titles or explicit duplicate links return **409**, and invalid input or self-links return **422**.

## Tests and SDK

Run these from the project root after setup. The backend tests use fresh temporary SQLite databases. Only the SDK demo requires a running API.

```bat
env\Scripts\python -m pytest -q
npm --prefix frontend run build
env\Scripts\python -m scripts.sdk_demo
```

The [SDK demo](scripts/sdk_demo.py) prints the graph totals and each note’s outgoing and incoming link counts. On a fresh install, expect **5 notes, 5 directed links**. After the walkthrough, expect **6 notes, 7 directed links**.

<details>
<summary><strong>Regenerate the Python SDK</strong> · OpenAPI Generator CLI 7.17.0</summary>

The [generation script](scripts/generate_sdk.py) exports the FastAPI schema locally and invokes the CLI. The bundled Java runtime is only needed for regeneration.

```bat
env\Scripts\python -m pip install "openapi-generator-cli[jdk4py]==7.17.0"
env\Scripts\python -m scripts.generate_sdk
env\Scripts\python -m pip install .\knowledge_sdk
```

Browse the [generated API and model documentation](knowledge_sdk/docs/).

</details>
