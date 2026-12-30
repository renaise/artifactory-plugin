"""Write the Artifactory plugin from the site's own catalog, so the plugin, the site and /mcp say the same thing.
Run: python3 build.py. It reads the live catalog; pass a file path to use another. Then commit what changed. Never hand-edit the generated files."""
import json, pathlib, sys, urllib.request
here = pathlib.Path(__file__).parent
src = sys.argv[1] if len(sys.argv) > 1 else "https://artifactory.codexfoundry.com/artifactory.json"
if src.startswith("https://"):
    req = urllib.request.Request(src, headers={"User-Agent": "artifactory-plugin-build"})
    c = json.loads(urllib.request.urlopen(req, timeout=20).read())
else:
    c = json.loads(pathlib.Path(src).read_text())
VERSION, SITE = "1.1.0", c["url"].rstrip("/")
SAY = "Make artifacts in Artifactory from plain words: social posts, posters, flyers and postcards. Get a link that opens as the artifact, ready to edit and download."
by = {"name": "Codex Foundry", "url": "https://codexfoundry.com"}
def put(path, v):
    p = here / path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(v if isinstance(v, str) else json.dumps(v, indent=2, ensure_ascii=False) + "\n")
put(".claude-plugin/marketplace.json", {"name": "artifactory", "description": "The Artifactory plugin, by Codex Foundry.", "owner": by, "plugins": [{"name": "artifactory", "source": "./plugins/artifactory", "description": SAY}]})
put("plugins/artifactory/.claude-plugin/plugin.json", {"name": "artifactory", "version": VERSION, "description": SAY, "author": by, "homepage": SITE, "license": "MIT", "keywords": ["artifacts", "posters", "social media", "design", "print"]})
put("plugins/artifactory/.mcp.json", {"mcpServers": {"artifactory": {"type": "http", "url": SITE + "/mcp"}}})
fmt = {f["id"]: f for f in c["formats"]}
of = lambda ch: "\n".join(f"- `{t['id']}`: {t['name']}. {fmt[t['format']]['platform']}, {fmt[t['format']]['name']}" for t in c["templates"] if t["channel"] == ch)
put("plugins/artifactory/skills/artifact/SKILL.md", f"""---
name: artifact
description: Make an artifact in Artifactory from a plain request: a social post, story, poster, flyer, postcard or other printed piece. Use when the person asks for a poster, an event graphic, an Instagram, LinkedIn or X post, a story, or a printed flyer, or says "artifactory".
---

# Artifact

Artifactory is an editor for artifacts at {SITE}. An artifact is any one piece: a social post, a story, a poster, a flyer, a postcard, a rack card. You choose the settings and hand back a link. The person opens it, edits it and downloads it as a PNG, a looping MP4 or a print-size PDF.

1. Read the request for five things: the title, what it is in one line, the place, the date and time, and what people should do.
2. Never make up a date, place, price, name or web address. If the title is missing, ask for it. Leave any other missing line out and say which ones are open.
3. Choose a design from the lists below. URL designs are social posts. IRL designs are printed pieces. If the request doesn't say which, ask.
4. If the person wants an object as the picture, call `find` on the artifactory server with `kind` set to `objects`. Otherwise leave it out, and the picture area stays empty for their own picture.
5. Call `artifact_link` with the settings. Give the person the link and list the lines that are still open.
6. For several sizes of one artifact, make one link for each size with the same words.

If the tools aren't available, build the address yourself:

`{SITE}/artifact?new=1&template=event&mark=LOW%20LIGHT&city=BROOKLYN&date=MARCH%2014`

The settings are `template`, `format`, `layout`, `object`, `mark` (title), `tag` (one line), `city` (place), `date`, `cta` (what to do) and `duration`. Every id is in {SITE}/artifactory.json.

## If you can drive a browser

Open the link and wait for the artifact to load. Then `await artifactory.set({{mark:"LOW LIGHT"}})` changes it and `await artifactory.png()` returns the finished picture. The full list is at {SITE}/llms.txt.

## Social posts (URL)

{of("url")}

## Printed pieces (IRL)

{of("irl")}

## What the server sees

It receives the settings you send and answers with a link. It stores nothing. The words are in the link itself, so don't put private details in a link that will be shared.
""")
put("README.md", f"""# Artifactory

{SAY}

Site: {SITE}

## Claude Code

```
/plugin marketplace add renaise/artifactory-plugin
/plugin install artifactory@artifactory
/reload-plugins
```

Then ask for one: "Make a flyer for Low Light, March 14, Brooklyn."

## Claude on the web and desktop

Open Customize, then Plugins. Choose Add, Add marketplace, and enter `renaise/artifactory-plugin`. Then connect the artifactory server on the plugin's page.

## Codex

```
codex plugin marketplace add renaise/artifactory-plugin
codex plugin add artifactory@artifactory
```

Start a new session afterwards.

## Anything else that speaks MCP

Add `{SITE}/mcp` as a streamable HTTP server. It needs no account or key.

## What it does

- `find` looks up {len(c['templates'])} designs, {len(c['formats'])} sizes and {len(c['objects'])} objects and backdrops.
- `artifact_link` turns settings into a link that opens as that artifact.

The server stores nothing and calls no model. The words on the artifact are part of the link.

## License

MIT, for the plugin.

---

Everything in `plugins/` and `.claude-plugin/` is written by `build.py` from the site's catalog.
""")
print("artifactory", VERSION, "from", src)
