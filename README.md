# Artifactory

Make artifacts in Artifactory from plain words: social posts, posters, flyers and postcards. Get a link that opens as the artifact, ready to edit and download.

Site: https://artifactory.codexfoundry.com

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

Add `https://artifactory.codexfoundry.com/mcp` as a streamable HTTP server. It needs no account or key.

## What it does

- `find` looks up 24 designs, 30 sizes and 262 objects and backdrops.
- `artifact_link` turns settings into a link that opens as that artifact.

The server stores nothing and calls no model. The words on the artifact are part of the link.

## License

MIT, for the plugin.

---

Everything in `plugins/` and `.claude-plugin/` is written by `build.py` from the site's catalog.
