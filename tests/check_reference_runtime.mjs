// Run the workspace's glossary code against the catalogue Python just built.
// Small stand-ins collect text and button actions; this checks behaviour
// without opening a browser or making claims about the page's appearance.
import assert from "node:assert/strict";
import fs from "node:fs";
import vm from "node:vm";

class Element {
  children = [];
  textContent = "";
  value = "";
  classList = { toggle() {} };
  append(...children) { this.children.push(...children); }
  appendChild(child) { this.append(child); }
  replaceChildren(...children) { this.children = children; }
  setAttribute() {}
  addEventListener() {}
  get text() { return this.textContent + this.children.map(child => child.text).join(" "); }
}

const catalogue = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const elements = new Map();
const element = id => {
  if (!elements.has(id)) elements.set(id, new Element());
  return elements.get(id);
};
const context = vm.createContext({
  document: { getElementById: element, createElement: () => new Element() },
  fetch: async () => ({ ok: true, json: async () => catalogue }),
});

// The reference section has no editor or Python-engine dependencies. Loading
// the real section keeps a changed data shape from passing a copied test stub.
const source = fs.readFileSync(new URL("../compose/dewmini.js", import.meta.url), "utf8");
const start = source.indexOf("const REFERENCE_KINDS =");
const end = source.indexOf("// -------------------------------------------------------------------- data", start);
assert.ok(start >= 0 && end > start, "The workspace reference section must be present");
vm.runInContext(source.slice(start, end), context);
await vm.runInContext("loadReference()", context);
assert.equal(vm.runInContext("referenceEntries.length", context), catalogue.entries.length);
const results = element("dm-reference-groups");
assert.ok(results.text.includes(catalogue.entries[0].term));
assert.ok(results.text.includes(catalogue.entries[0].origins[0].title));

element("dm-reference-search").value = "no-term-can-match-this-928173";
vm.runInContext("renderReference()", context);
assert.equal(results.children.length, 0);
assert.equal(element("dm-reference-status").textContent, "Nothing matches that.");

element("dm-reference-search").value = "";
vm.runInContext('referenceFilters.subjects.add("computing"); renderReference()', context);
const expected = catalogue.entries.filter(entry => entry.subjects.includes("computing"));
assert.ok(expected.length > 0);
assert.equal(element("dm-reference-status").textContent,
  `${expected.length} of ${catalogue.entries.length} terms, from every tutorial.`);
assert.ok(results.text.includes(expected[0].term));
console.log("Workspace glossary loading, attribution, search, and subject filtering passed.");
