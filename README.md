# On Security

**Foundations of security in the age of artificial intelligence**  
Mateo Petel · 20 December 2026 revision

> What will the system permit under the rules now in force? What will it still do by virtue of decisions already taken?

[Read online](https://fraware.github.io/On-Security/) · [Read on GitHub](docs/editions/2026-12-20/on-security.md)

The manuscript examines how authority extends through changes to software and to the institutions responsible for it. The five parts lead to fifteen principles of security and a formal appendix. The bibliography links to 121 sources.

## Reading paths

- [The duration of authority](https://fraware.github.io/On-Security/editions/2026-12-20/#s9) examines how an earlier decision governs later execution.
- [The fifteen principles](https://fraware.github.io/On-Security/editions/2026-12-20/#principles) state the responsibilities that an independent party has grounds to examine.
- [Formal foundations](https://fraware.github.io/On-Security/editions/2026-12-20/#formal) develops the conditions under which a record supports a decision.

## Citation

Petel, Mateo. *On Security. Foundations of security in the age of artificial intelligence.* 20 December 2026 revision. https://fraware.github.io/On-Security/editions/2026-12-20/

The dated address identifies the manuscript consulted. Include the section or principle number for a specific claim. The [edition record](https://fraware.github.io/On-Security/editions/) lists the available versions. Preserve earlier versions at their original paths for future readers.

The revision of 20 December changes only the opening paragraph. The [original edition](https://fraware.github.io/On-Security/editions/2026-12/) retains its original wording. Its typeset copy is stored in the repository archive outside the published site.

## Maintaining the site

The main branch contains the source and the static site in `docs/`. Run these commands from the repository root with Python 3.10 or later.

```sh
python3 build.py
python3 check.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open http://127.0.0.1:8000/ for a local preview. The build uses the Python standard library. The manuscript and bibliography are ordinary HTML. Text size and an optional bookmark are stored locally on the reading device.

## Publishing a revision

GitHub Pages serves the root of the `gh-pages` branch. The `main` branch is the editorial source. Each release places the exact Git tree from `main:docs` at the root of `gh-pages`. Preserve the previous release as the parent of each new release commit. Verify that both trees match and check the Pages deployment in [Actions](https://github.com/fraware/On-Security/actions).

For a revised text, add a dated directory under `docs/editions/` and retain the earlier files and their anchors. Register the new edition in the generator and update the current edition link. Record the changes at the edition record and test an earlier citation alongside the new version.
