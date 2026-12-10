# Week 1 explainers: Multi-omics and Big Data in Biomedicine

Twelve self-contained HTML explainers. Each file includes its own CSS and JavaScript, with no libraries, fonts, network requests or tracking. Open `index.html` for the gallery.

| File | Concept | Type |
|---|---|---|
| 01-omics-layers.html | Omics layers, central dogma, single- vs multi-omics, genome-first vs phenotype-first | animation |
| 02-histone-code.html | Reading histone marks (H3K36me3), plus a decoder for other marks | animation + interactive |
| 03-mofa-factorisation.html | MOFA worked example: Y = W × Z, loadings, scores, shared factors | animation + interactive |
| 04-power-analysis.html | Sample size, effect size, variance, α and power: solve for any one | interactive |
| 05-sequencing-by-synthesis.html | Illumina library prep, bridge amplification, SBS cycles, paired-end | animation |
| 06-nanopore.html | Nanopore current, squiggle, basecalling, 5mC, read lengths | animation |
| 07-long-vs-short-reads.html | Why short reads fail in repeats and long reads resolve them | animation |
| 08-coverage-depth-breadth.html | Depth vs breadth, simulated sequencing | interactive |
| 09-n50-l50.html | N50/L50 worked example + calculator | animation + interactive |
| 10-fastq-quality-trimming.html | FASTQ, Phred/ASCII, quality and adapter trimming, paired-end sync, MAPQ | animation + interactive |
| 11-coordinates-bed-gtf.html | 1-based closed (GTF) vs 0-based half-open (BED) | interactive |
| 12-burrows-wheeler.html | BWT, suffix array, LF mapping, backward search | animation + interactive |

## Controls

- **Play / Back / Next**, the step dots, or the ← → keys. **↻** replays the current step.
- Animations respect the operating system's *reduce motion* setting (they jump to the end state).

## URL options

- `?embed`: hides the explainer's own title (use inside Canvas, where the page already has a heading).
- `09-n50-l50.html?nx=50`: only offers N50/L50, so students still have to work out the N90/L90 challenge by hand.

## Hosting on GitHub Pages

1. Put this `animations/` folder in a GitHub repository (it can be the repository root or a `docs/` folder).
2. Repository **Settings → Pages**: deploy from branch, and pick the folder.
3. After a minute the gallery is live at `https://<user>.github.io/<repo>/` (or `/docs/`).

## Embedding in Canvas

Canvas removes `<script>` tags typed into a page, so the explainers must be hosted (e.g. on GitHub Pages) and shown in an iframe:

1. Open the GitHub Pages gallery (`index.html`) and click **Copy embed code** on the explainer you want. The snippet already contains the right URL and a suggested height.
2. In Canvas, edit a Page, switch to the **HTML editor** (`</>`), and paste the snippet:

```html
<iframe src="https://<user>.github.io/<repo>/05-sequencing-by-synthesis.html?embed"
        width="100%" height="660" style="border:0;max-width:1000px"
        title="Illumina sequencing by synthesis" loading="lazy" allowfullscreen></iframe>
```

3. If part of an explainer is cut off at the bottom, increase `height`. The suggested heights assume a typical Canvas content width. The power analysis page stacks its controls on narrow screens and needs more height there.

Some institutions restrict which domains Canvas will iframe. If the embed shows a blank box, ask your Canvas admin to allow `*.github.io`.

## Editing

Each file holds all of its content. Step titles and captions sit in a `steps` array near the bottom of every file (`title`, `text`), so wording can be changed without touching the animation code. The shared mini animation engine is copied at the top of each script block, so every file stays independent.
