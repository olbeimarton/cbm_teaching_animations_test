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
| 13-central-dogma.html | The central dogma, reverse transcription, RNA → RNA, and the 2026 peptide → DNA and protein-templated DNA results | animation |
| 14-anatomy-of-a-gene.html | Gene anatomy (enhancer → poly(A)), splicing, alternative splicing, non-coding RNA classes | animation + interactive |
| 15-transcriptomics.html | What RNA-Seq measures, platforms from qPCR to spatial, the count matrix, eQTLs, public repositories | animation |
| 16-proteomics.html | mRNA vs protein, dynamic range, bottom-up mass spectrometry, affinity panels, PTMs, missingness | animation |
| 17-metabolomics-lipidomics.html | Metabolite classes, LC-MS/GC-MS/NMR, targeted vs untargeted, volatility, GEMs and flux | animation |
| 18-microbiome.html | 16S vs shotgun metagenomics, the meta-omics layers, compositional data | animation |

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

## Colour palette

Every explainer and the index page draw from one palette:

| Hex | Used for |
| --- | --- |
| `#0000CD` | the main accent: Play button, step counter, active step dot, `<b>` terms in captions, and the primary subject of most figures |
| `#000080` | the darker blue: stable or upstream things (the genome layer), secondary labels, text on pale blue fills |
| `#7B68EE` | the lighter blue: a second series alongside the accent, UTRs, the epigenome layer |
| `#C71585` | a distinct fourth category: regulatory DNA in explainer 14, lncRNA, phosphorylation |
| `#FF0000` | errors, failures, "this does not happen", discarded data, the phenotype layer |
| `#FF4500` | warnings and intermediate states: borderline quality, the metabolome layer, methylation |
| `#006400` | good or added: passing quality, protein, the cap and poly(A) tail, the proteome layer |
| `#F5F5F5` | the figure background (the `.stage` panel). The page itself stays white so the figure reads as a panel on the page |

Each file sets the accent as a CSS custom property (`--accent`) and repeats the drawing colours as literal constants near the top of its script (`IB`, `VIO`, `RED`, `GRN`, `AMB`, `TEAL`, `PINK`), because SVG attributes written from JavaScript need literal values. If you change one, change the other to match.

Pale derivatives of these colours (for example `#a6a6eb`, `#ffd0b8`, `#dbe8db`) appear as fills behind dark text, where a saturated colour would make the label unreadable.

Where a figure needs more distinct colours than the palette has — the ten contigs in `09-n50-l50.html`, the five taxa in `18-microbiome.html` — the palette is cycled and then extended with grey and the pale derivatives.

## Sources cited inside the explainers

`13-central-dogma.html` cites, and its content is drawn from:

- Crick, F. *Central dogma of molecular biology.* Nature 227, 561–563 (1970).
- Shi, L., Senissar, M., Leistner, K., Jers, C. & Mijakovic, I. *From peptides to DNA: all required steps can be catalyzed.* PNAS 123(9), e2534387123 (2026). doi:10.1073/pnas.2534387123
- Deng, P., Lee, H., Armijo, C., Wang, H. & Gao, A. *Protein-templated synthesis of dinucleotide repeat DNA by an antiphage reverse transcriptase.* Science 392, eaed1656 (2026). doi:10.1126/science.aed1656

Note on the DRT3 explainer: it covers the division of labour between Drt3a (ncRNA-templated poly(GT) strand) and Drt3b (protein-templated poly(AC) strand) and the anti-phage role. It deliberately does not go into the downstream mechanism (e.g. the role of host nucleases), which secondary coverage reports inconsistently.

Gene-count figures in `14-anatomy-of-a-gene.html` are rounded GENCODE human annotation values and are labelled as approximate; update them if you want a specific release's numbers.

## Explainers 15-18: the omics layers

These four follow the Week 1 notes section by section and are deliberately simpler than 01-14: five or six steps each, no interactive panels. They are intended to be shown while introducing each layer.

Figures to check before reuse: the dynamic-range values in `16-proteomics.html` are order-of-magnitude illustrations rather than measured numbers, and the panel sizes quoted for Olink and SomaScan change with each product generation.

`build-15-18.py` is the script that generated explainers 15-18 from one shared template, so that the animation engine is identical in all four. The four HTML files are self-contained and can be edited directly - but if you then re-run the script it will overwrite them, so either edit the script or delete it once you start editing the HTML by hand.
