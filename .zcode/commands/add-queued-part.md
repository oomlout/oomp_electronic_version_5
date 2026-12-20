---
description: Add one ranked OOMP component through the single-file intake
argument-hint: <queue rank>
skills: control-browser
---

Add only rank $ARGUMENTS from `queue/recommended_parts_ranked.md` in this repository. If the rank is missing, ask for it.

For a generic two-terminal indicator LED, follow the package convention in
`kicad_agents/ASTRA_PART_INTAKE.md#generic-two-terminal-indicator-leds` in place
of the distributor, datasheet and marking steps below. Check the library pin and
pad mapping, then use the same create-only command and exact validation.

For parts that use distributor research, use the distributor sites in the order below. Google search is disabled for this task, including WebFetch and shell requests. Search through the distributor sites' own search fields.

For each assigned item, create a folder under config/zcode_part_details for that part. Give it the canonical OOMP ID derived from your planned taxonomy and create a research subfolder inside it. If an existing research-only folder matches this assigned item, reuse it and its taxonomy-derived folder name. Before downloading, change the shell working directory to that research folder so relative filenames stay there. Save PDFs, HTML and notes in that research subfolder. Change back to the repository root for the intake command. The research directory is ignored by Git. Do not change other part folders.

1. When Roboclick supplies the assigned item, use it directly. Otherwise read just the assigned queue heading or table row for the order code or distinguishing specifications. Check existing folder names and the family population file for duplicates. Limit command output to matching lines.
2. Discover the sources yourself. Call `Skill` with `browser-use:control-browser`, then `LocalToolSearch` with `{"query":"select:mcp__node_repl__js"}`. Invoke that tool via `DeferredToolCall` with its exact name and JavaScript in `input.code`. Follow the skill's bootstrap in every call. Evaluate `ZCODE_PLUGIN_ROOT` inside that Node tool, where the plugin supplies it. The Bash environment is separate and cannot establish whether the browser tool has the variable. In the in-app browser, navigate to the LCSC homepage and search using the site's own search field for the part number or distinguishing specifications. Inspect results, choose a matching listing, and follow its datasheet link. If LCSC lacks a usable match or document, search DigiKey next, then Mouser. Adapt to the controls you observe and allow pages to load. Do not solve or bypass verification challenges. Record search terms, listing and document URLs.
Each Node browser call starts fresh. Include the following bootstrap in every browser call, including the call that opens a tab. Then use `await browser.tabs.list()`, `await browser.tabs.get(id)`, and the tab's documented methods. Do not use `agent.documentation` or Playwright's global page.

```js
const root = process.env.ZCODE_PLUGIN_ROOT ?? process.env.CLAUDE_PLUGIN_ROOT;
const { join } = await import("node:path");
const { pathToFileURL } = await import("node:url");
const { setupBrowserRuntime } = await import(pathToFileURL(join(root, "scripts", "browser-client.mjs")).href);
await setupBrowserRuntime({ globals: globalThis });
const browser = await agent.browsers.get("iab");
```

LCSC search steps observed on its home page:

1. Open the LCSC home page in one in-app tab. If a cookie notice appears, you may click `Accept All Cookies` or close it to continue.
2. Start with the component type, value and package when known, such as `22 ohm 0603 resistor array`. For an identifiable IC, microcontroller or similar part with a clearly specified orderable MPN, search that full MPN. Do not invent or combine a manufacturer, family and value into an unverified part code. The search field has accessible name `search input` and placeholder `Part # / Keyword`. Use `tab.playwright.getByRole("textbox", {name: "search input"})` and `fill(query)`. The magnifying-glass control is a button with accessible name `search button`. Click `tab.playwright.getByRole("button", {name: "search button", exact: true})`. Use the name of the button, not the enclosing `search input search button` control. Do not assume that filling alone submits the search.
3. Immediately list browser tabs. LCSC may navigate the existing tab or open a results tab. Identify the tab by its current title or URL, get that tab, then wait for its results table. A category page may show an initial zero-results loading state before populated rows arrive. Read a fresh `domSnapshot()` from the results tab.
4. Search results are table rows with MPN, manufacturer, description, package, resistance, number of resistors and pins. Examine the rows for an obvious match first. Use the detailed requirements to compare or filter candidates if needed, and add one distinctive term to the query only when results remain ambiguous. Each row contains a product detail link and a separate `<manufacturer> <MPN> Datasheet` link. Inspect complete rows and verify the requested specifications, then click the matching MPN's detail page. A category search for an array can return both 0402x4 and 0603x4 packages, so check the package column. Follow the datasheet link for the selected row and verify the actual document.

3. If a distributor search stays loading, fails twice, or has no relevant results after a reasonable wait, search the next distributor. Do not repeat a failed browser action. Save browser snapshots and downloaded files in the assigned part folder's research subfolder. A PDF viewer can return HTML. Check that document bytes start with `%PDF-` and extract relevant pages with Python requests, io.BytesIO and pypdf.PdfReader. If access fails, use the next distributor. Read config/zcode_part_details/README.md. Use one same-family example for taxonomy and the guide for field names. Verify the part, package, ratings, dimensions and pins against the actual PDF. Cite revision and printed pages.
4. For a KiCad model, check the official footprint and download the matching versioned STEP to memory to compute its SHA-256. Include its URL and digest only after verification. Record unresolved board matches or CAD details in `drawing_handoff`.

For resistor arrays, count physical terminals separately from resistor elements. Four isolated resistors require eight contacts. Check each numbered contact and resistor pair in the actual drawing. Never guess lead style, pin numbering or dimensions. Do not include any KiCad ID unless you have opened the official library entry and verified it exists and matches the package and pinout. Omit unavailable assets and describe what remains unknown.

Only put an MPN or distributor SKU in the YAML after observing an exact matching product listing. Do not invent an order code from a family numbering scheme or put placeholders in URLs. Four isolated resistors have no shared power or ground pins. Do not label any terminals V+ or GND. If the exact component, pin mapping, or dimensions cannot be verified, stop and report the evidence gap instead of creating working.yaml. Existing files in research may be drafts and are not verified sources.

A new part does not require an existing entry in a family population file. The YAML intake adds the new record. Use a nearby family entry only to establish taxonomy, and treat the exact-check command output as the validation result.
5. Use the same taxonomy that produced the part folder name. Save your YAML by running `python -B zcode_part_details.py add` with the complete mapping on stdin from the project root. With Bash use a quoted heredoc (`<<'YAML'`), with PowerShell use the here-string in the guide. Run the command and read the printed path. Returning a code block alone leaves the task unfinished.
6. Open the file you just created. Check its actual `dimensions_mm` numbers against the drawing, including body width and overall lead span for leaded packages. Check each numbered pin and family taxonomy level. Correct your own new file if needed. Run `python -B action_generate.py --filter <printed-folder-name> --exact --check`. Report the saved path, result and unknowns. Stop for review here.
