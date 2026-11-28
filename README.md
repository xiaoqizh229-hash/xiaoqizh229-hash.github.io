# Xiaoqi Zhang — Academic Homepage

A responsive academic homepage with a CV, research interests, education, appointments, grants, publications, teaching, books, awards, service, and a research-project showcase.

Site: https://xiaoqizh229-hash.github.io/

## Update content

Edit `content.json`, then rebuild the HTML:

```powershell
python scripts/build.py
```

The site uses plain HTML, CSS, and JavaScript, with no runtime dependencies or tracking. GitHub Pages serves the root of the `main` branch; `.nojekyll` keeps it as a static site.

- `content.json`: curated public academic information and project overviews.
- `styles.css`: responsive light and dark themes.
- `script.js`: navigation, theme preferences, project filters, and publication search.
- `assets/portrait.jpg`: the portrait from the author's HPU faculty page.
- `assets/Xiaoqi_Zhang_CV.pdf`: public copy of the provided three-page CV, with the personal phone number removed. The original CV was not changed.

Existing research and software repositories retain their original visibility. Private repositories are represented only by brief descriptions and links; their code, datasets, internal instructions, and private README files are not included here. The agent-evolution project is identified as an adaptation of the upstream EvE framework.

Academic content is based on the author's November 2026 CV and confirmed teaching information. Journal labels are reproduced from that CV and are not fetched dynamically. Accepted work is explicitly marked.

© Xiaoqi Zhang. Existing project repositories retain their own licenses and access terms.
