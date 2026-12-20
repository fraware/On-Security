# On Security

**Foundations of security in the age of artificial intelligence**  
Mateo Petel · December 2026 manuscript

> What will the system permit under the rules now in force? What will it still do by virtue of decisions already taken?

[Read online](https://fraware.github.io/On-Security/editions/2026-12/) · [Read on GitHub](docs/editions/2026-12/on-security.md) · [PDF](docs/editions/2026-12/on-security.pdf) · [Collected Works](https://fraware.github.io/On-Security/)

The manuscript examines how authority extends through changes to software and to the institutions responsible for it. The five parts lead to fifteen principles of security and a formal appendix. The bibliography links to 121 sources.

## Reading paths

- [The duration of authority](https://fraware.github.io/On-Security/editions/2026-12/#s9) examines how an earlier decision governs later execution.
- [The fifteen principles](https://fraware.github.io/On-Security/editions/2026-12/#principles) state the responsibilities that an independent party has grounds to examine.
- [Formal foundations](https://fraware.github.io/On-Security/editions/2026-12/#formal) develops the conditions under which a record supports a decision.

## Citation

Petel, Mateo. *On Security. Foundations of security in the age of artificial intelligence.* December 2026 manuscript. https://fraware.github.io/On-Security/editions/2026-12/

The dated address identifies the manuscript consulted. Include the section or principle number for a specific claim. The [edition record](https://fraware.github.io/On-Security/editions/) lists the available versions. Preserve earlier versions at their original paths for future readers.

## Maintaining the site

The main branch contains the source and the static site in `docs/`. Run these commands from the repository root with Python 3.10 or later.

```sh
python3 build.py
python3 check.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open http://127.0.0.1:8000/ for a local preview. The build uses the Python standard library. The manuscript and bibliography are ordinary HTML. Search runs in the browser. Text size and an optional bookmark are stored locally on the reading device.

## Publishing a revision

GitHub Pages serves the root of the `gh-pages` branch. The `main` branch is the editorial source. Each release places the exact Git tree from `main:docs` at the root of `gh-pages`. Preserve the previous release as the parent of each new release commit. Verify that both trees match and check the Pages deployment in [Actions](https://github.com/fraware/On-Security/actions).

For a revised text, add a dated directory under `docs/editions/` and retain the earlier files and their anchors. Update the catalogue and search index to identify each version. Record the changes at the edition record and test an earlier citation alongside the new version.

## Credits

The illustration of the Alps was generated with AI. The cover ornaments are geometric SVG drawings. [Inter](docs/assets/inter-license.txt) is distributed under the SIL Open Font License.
