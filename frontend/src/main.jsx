import React, { useCallback, useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import axios from "axios";
import Markdown from "react-markdown";
import MapView from "./Map";
import "./style.css";

const api = axios.create({ baseURL: "/api" });
function failure(err) {
  const d = err.response?.data?.detail;
  return typeof d === "string"
    ? d
    : Array.isArray(d)
      ? d.map((e) => e.msg).join(". ")
      : "Could not reach the notebook. Check that the API is running.";
}

function Composer({ saved, cancel, initialTitle }) {
  const [title, setTitle] = useState(initialTitle);
  const [content, setContent] = useState("");
  const [labels, setLabels] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const [suggestions, setSuggestions] = useState([]);
  const parts = labels.split(",");
  const prefix = parts.at(-1).trim();
  const chosen = parts.slice(0, -1).map((value) =>
    value.normalize("NFKC").trim().replace(/^#+/, "").trim().toLowerCase(),
  );
  useEffect(() => {
    const controller = new AbortController();
    const timer = setTimeout(async () => {
      try {
        const response = await api.get("/tags/", {
          params: { prefix },
          signal: controller.signal,
        });
        setSuggestions(response.data);
      } catch (err) {
        if (!controller.signal.aborted) setError(failure(err));
      }
    }, 120);
    return () => {
      clearTimeout(timer);
      controller.abort();
    };
  }, [prefix]);
  async function submit(e) {
    e.preventDefault();
    setBusy(true);
    setError("");
    try {
      const { data } = await api.post("/notes/", {
        title,
        content,
        tags: labels
          .split(",")
          .map((t) => t.trim())
          .filter(Boolean),
      });
      saved(data.id);
    } catch (err) {
      setError(failure(err));
    } finally {
      setBusy(false);
    }
  }
  return (
    <form onSubmit={submit}>
      <p className="eyebrow">Field notes / Compose</p>
      <h1>New note</h1>
      <label>
        Title
        <input
          autoFocus
          required
          maxLength={160}
          value={title}
          onChange={(e) => setTitle(e.target.value)}
        />
      </label>
      <label>
        Body
        <textarea
          rows="9"
          maxLength={100000}
          placeholder="Write in Markdown. Connect an idea with [[Note title]]."
          value={content}
          onChange={(e) => setContent(e.target.value)}
        />
      </label>
      <label>
        Tags
        <input
          value={labels}
          placeholder="Separate tags with commas"
          onChange={(e) => setLabels(e.target.value)}
        />
      </label>
      <div className="chips">
        {suggestions
          .filter((t) => !chosen.includes(t))
          .slice(0, 8)
          .map((t) => (
            <button
              type="button"
              key={t}
              onClick={() =>
                setLabels([...labels.split(",").slice(0, -1), t, ""].join(", "))
              }
            >
              # {t}
            </button>
          ))}
      </div>
      {error && <p role="alert">{error}</p>}
      <div className="actions">
        <button className="primary" disabled={busy}>
          Save note
        </button>
        <button type="button" onClick={cancel}>
          Cancel
        </button>
      </div>
    </form>
  );
}

function Connections({ title, notes, open }) {
  return (
    <section className="connections">
      <h3>
        {title} <small>{notes.length}</small>
      </h3>
      {notes.length ? (
        notes.map((n) => (
          <button key={n.id} onClick={() => open(n.id)}>
            {n.title}
            <span>↗</span>
          </button>
        ))
      ) : (
        <p className="muted">None yet</p>
      )}
    </section>
  );
}

function Reader({ note, graph, open, compose, refresh, filter }) {
  const [target, setTarget] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const candidates = graph.nodes.filter(
    (n) => n.id !== note.id && !note.linked_notes.some((l) => l.id === n.id),
  );
  const normalize = (value) =>
    value.normalize("NFKC").trim().replace(/\s+/g, " ").toLowerCase();
  const destinations = new Map(
    note.linked_notes.map((n) => [normalize(n.title), n.id]),
  );
  const body = note.content.replace(
    /\[\[([^\[\]\r\n]+)\]\]/g,
    (original, title) => {
      const id = destinations.get(normalize(title));
      return id ? "[" + title + "](#note-" + id + ")" : original;
    },
  );
  async function link(e) {
    e.preventDefault();
    setBusy(true);
    setError("");
    try {
      await api.patch("/notes/" + note.id + "/link", {
        target_id: Number(target),
      });
      setTarget("");
      refresh();
    } catch (err) {
      setError(failure(err));
    } finally {
      setBusy(false);
    }
  }
  return (
    <article>
      <p className="eyebrow">
        Field notes / Note {String(note.id).padStart(3, "0")}
      </p>
      <h1>{note.title}</h1>
      <p className="muted">Added {note.created_at.slice(0, 10)}</p>
      <div className="chips">
        {note.tags.map((t) => (
          <button key={t} onClick={() => filter(t)}>
            # {t}
          </button>
        ))}
      </div>
      <div className="prose">
        <Markdown
          components={{
            a: ({ href, children }) => {
              const id = /^#note-(\d+)$/.exec(href || "");
              return (
                <a
                  href={href}
                  onClick={
                    id
                      ? (e) => {
                          e.preventDefault();
                          open(Number(id[1]));
                        }
                      : undefined
                  }
                >
                  {children}
                </a>
              );
            },
          }}
        >
          {body}
        </Markdown>
      </div>
      <div className="pair">
        <Connections
          title="Outgoing links"
          notes={note.linked_notes}
          open={open}
        />
        <Connections title="Backlinks" notes={note.backlinks} open={open} />
      </div>
      {note.unresolved_titles.length > 0 && (
        <section>
          <h3>Waiting for a note</h3>
          <div className="chips">
            {note.unresolved_titles.map((t) => (
              <button key={t} onClick={() => compose(t)}>
                Create “{t}” ↗
              </button>
            ))}
          </div>
        </section>
      )}
      {candidates.length > 0 && (
        <form className="linker" onSubmit={link}>
          <label>
            Link this note to
            <select
              required
              value={target}
              onChange={(e) => setTarget(e.target.value)}
            >
              <option value="">Choose a note…</option>
              {candidates.map((n) => (
                <option key={n.id} value={n.id}>
                  {n.title}
                </option>
              ))}
            </select>
          </label>
          <button disabled={!target || busy}>Add link</button>
        </form>
      )}
      {error && <p role="alert">{error}</p>}
    </article>
  );
}

function App() {
  const [page, setPage] = useState("read"),
    [initialTitle, setInitialTitle] = useState("");
  const [keyword, setKeyword] = useState(""),
    [tag, setTag] = useState("");
  const [notes, setNotes] = useState(null),
    [tags, setTags] = useState([]),
    [selected, select] = useState(null);
  const [note, setNote] = useState(null),
    [graph, setGraph] = useState({ nodes: [], edges: [] });
  const [revision, bump] = useState(0),
    [errors, setErrors] = useState({});
  const refresh = useCallback(() => bump((r) => r + 1), []);
  function notifyChange() {
    refresh();
    if ("BroadcastChannel" in window) {
      const channel = new BroadcastChannel("threadnote-changes");
      channel.postMessage("changed");
      channel.close();
    }
  }
  const open = useCallback((id) => {
    select(id);
    setPage("read");
  }, []);
  function compose(title = "") {
    setInitialTitle(title);
    setPage("write");
  }
  function report(key, msg) {
    setErrors((v) => ({ ...v, [key]: msg }));
  }
  useEffect(() => {
    const ac = new AbortController();
    Promise.all([
      api.get("/graph/", { signal: ac.signal }),
      api.get("/tags/", { signal: ac.signal, params: { limit: 500 } }),
    ])
      .then(([g, t]) => {
        setGraph(g.data);
        setTags(t.data);
        select((id) => id ?? g.data.nodes[0]?.id ?? null);
        report("index", "");
      })
      .catch((e) => {
        if (!ac.signal.aborted) report("index", failure(e));
      });
    return () => ac.abort();
  }, [revision]);
  useEffect(() => {
    const ac = new AbortController();
    const timer = setTimeout(
      () =>
        api
          .get("/notes/", { params: { keyword, tag }, signal: ac.signal })
          .then((r) => {
            setNotes(r.data);
            report("list", "");
          })
          .catch((e) => {
            if (!ac.signal.aborted) report("list", failure(e));
          }),
      100,
    );
    return () => {
      clearTimeout(timer);
      ac.abort();
    };
  }, [keyword, tag, revision]);
  useEffect(() => {
    if (!selected) return;
    const ac = new AbortController();
    api
      .get("/notes/" + selected, { signal: ac.signal })
      .then((r) => {
        setNote(r.data);
        report("note", "");
      })
      .catch((e) => {
        if (!ac.signal.aborted) report("note", failure(e));
      });
    return () => ac.abort();
  }, [selected, revision]);
  useEffect(() => {
    const update = () => {
      if (!document.hidden) refresh();
    };
    window.addEventListener("focus", update);
    const channel =
      "BroadcastChannel" in window
        ? new BroadcastChannel("threadnote-changes")
        : null;
    if (channel) channel.onmessage = refresh;
    return () => {
      window.removeEventListener("focus", update);
      channel?.close();
    };
  }, [refresh]);
  return (
    <>
      <header>
        <div className="brand">
          <b aria-hidden="true">⌘</b> Threadnote
        </div>
        <nav>
          <button aria-pressed={page !== "map"} onClick={() => setPage("read")}>
            Notebook
          </button>
          <button aria-pressed={page === "map"} onClick={() => setPage("map")}>
            Connection map
          </button>
        </nav>
        <button className="new" onClick={() => compose()}>
          ＋ New note
        </button>
      </header>
      <div className="shell">
        <aside>
          <p className="eyebrow">Collection</p>
          <h2>Note index</h2>
          <input
            aria-label="Search notes"
            type="search"
            placeholder="Search notes…"
            value={keyword}
            onChange={(e) => setKeyword(e.target.value)}
          />
          <select
            aria-label="Filter by tag"
            value={tag}
            onChange={(e) => setTag(e.target.value)}
          >
            <option value="">All tags</option>
            {tags.map((t) => (
              <option key={t} value={t}>
                # {t}
              </option>
            ))}
          </select>
          <div className="count">{notes?.length ?? "…"} notes</div>
          <div className="index">
            {notes?.map((n) => (
              <button
                key={n.id}
                className={n.id === selected ? "active" : ""}
                onClick={() => open(n.id)}
              >
                {n.title}
                <small>
                  {n.tags.map((t) => "#" + t).join("  ") || "Untagged"}
                </small>
              </button>
            ))}
          </div>
          {notes?.length === 0 && <p>No matching notes.</p>}
        </aside>
        <main>
          {Object.values(errors).filter(Boolean).length > 0 && (
            <div role="alert">
              {[...new Set(Object.values(errors).filter(Boolean))].join(" ")}{" "}
              <button onClick={refresh}>Retry</button>
            </div>
          )}
          {page === "write" ? (
            <Composer
              initialTitle={initialTitle}
              cancel={() => setPage("read")}
              saved={(id) => {
                setKeyword("");
                setTag("");
                open(id);
                notifyChange();
              }}
            />
          ) : page === "map" ? (
            <MapView graph={graph} selected={selected} open={open} />
          ) : note && note.id === selected ? (
            <Reader
              key={note.id}
              note={note}
              graph={graph}
              open={open}
              compose={compose}
              refresh={notifyChange}
              filter={setTag}
            />
          ) : (
            <p>
              {notes?.length === 0 && !selected
                ? "Your notebook is empty. Create your first note."
                : "Opening notebook…"}
            </p>
          )}
        </main>
      </div>
    </>
  );
}
createRoot(document.getElementById("root")).render(<App />);
