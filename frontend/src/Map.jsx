import React, { useEffect, useRef } from "react";
import cytoscape from "cytoscape";

export default function MapView({ graph, selected, open }) {
  const host = useRef(null);
  useEffect(() => {
    const cy = cytoscape({
      container: host.current,
      elements: [
        ...graph.nodes.map((n) => ({
          data: { id: String(n.id), label: n.title },
          classes: n.id === selected ? "selected" : "",
        })),
        ...graph.edges.map((e) => ({
          data: { source: String(e.source), target: String(e.target) },
        })),
      ],
      layout: { name: "circle", padding: 60, avoidOverlap: true },
      style: [
        {
          selector: "node",
          style: {
            "background-color": "#40766b",
            width: 19,
            height: 19,
            label: "data(label)",
            "text-margin-y": -8,
            color: "#203d37",
            "font-size": 12,
            "text-background-color": "#f8f8f1",
            "text-background-opacity": 1,
          },
        },
        {
          selector: ".selected",
          style: { "background-color": "#bb562f", width: 26, height: 26 },
        },
        {
          selector: "edge",
          style: {
            width: 1.5,
            "line-color": "#93a69d",
            "target-arrow-color": "#748c7f",
            "target-arrow-shape": "triangle",
            "curve-style": "bezier",
          },
        },
      ],
    });
    cy.on("tap", "node", (e) => open(Number(e.target.id())));
    const observer = new ResizeObserver(() => {
      cy.resize();
      cy.fit(undefined, 56);
    });
    observer.observe(host.current);
    return () => {
      observer.disconnect();
      cy.destroy();
    };
  }, [graph, selected, open]);
  return (
    <section>
      <p className="eyebrow">Atlas</p>
      <h1>Connection map</h1>
      <p className="muted">
        {graph.nodes.length} notes · {graph.edges.length} directed links
      </p>
      <div
        className="canvas"
        ref={host}
        aria-label="Directed map of note connections"
      />
      <h3>Explore a note</h3>
      <div className="chips">
        {graph.nodes.map((n) => (
          <button key={n.id} onClick={() => open(n.id)}>
            {n.title} ↗
          </button>
        ))}
      </div>
    </section>
  );
}
