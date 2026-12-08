# Portfolio maintenance

The approved Home, Research and Talks pages are standalone HTML integrated with the existing Jekyll build:
- Home: _pages/about.html, published at /
- Research: _pages/research.html, published at /research/
- Talks: _pages/talks.html, published at /talks/

Shared styles and interactions are in styles.css and app.js. Approved figures, the portrait and the current CV are under assets/. Existing legacy pages and individual talk records remain in the repository.

Research projects are newest first. Summaries explain the approach, discovery and significance, preserving uncertainty. PDS 456 groups the Nature and PASJ papers and their respective Figure 2 images. The quiescent-galaxy project includes the ICE-CSIC press release and Astrobites coverage. Inflow acceptance was November 24, 2026.

Website copy is English except Chinese text already present on the original site. Headings have no trailing periods; body punctuation is preserved. Use direct scientific language for About and Contact.

Talks was populated from the three original _talks records, retaining dates, venues, locations and recording links. When adding a recording, update the source record, the Talks page and assets/talks.json together. assets/sources.json records the selected research metadata.

Pull requests are built with the official GitHub Pages Jekyll action, then scripts/validate_site.py checks the generated output. The existing GitHub Pages workflow publishes master. Preview servers, QA browser profiles and scratch files are not production source.

The pre-redesign snapshot is preserved in branch codex/backup-before-redesign-2026-12-01 at commit 332678b415622e635d515d50326b3f2dd1e96e49.


The approved black theme applies to Home, Research and Talks. Preserve neutral dark surfaces, readable light text and the original scientific figure colors. Page metadata declares the dark color scheme; a version query on the shared stylesheet refreshes cached light-theme visits.

Research is a curated set of six projects, newest first: inflow, quiescent galaxy, PDS 456, X-ray lags, systematic wind response, ESO 362-G18. Do not automatically add the remaining first-author CV papers. Inflow uses main-text Figure 3 from arXiv:2610.10267v2 (PDF page 4), comparing the apparent inflow velocity and redshift of UFI candidates. Preserve its candidate status and November 24, 2026 acceptance date. The original five projects and their selected figures remain unchanged.

The light-theme release is preserved in branch codex/backup-before-dark-theme-2026-12-01 at commit cf8bf96d6b9e6046d58158ac95ed0362e05b9b2b. Local preview and QA files are not included in the repository.

The approved PASJ PDS 456 Figure 2 asset contains only its left panel (wind velocity versus ionization); its caption omits column density. The X-ray lags Figure 2 asset contains the original first and third columns, arranged as three rows and two columns, comparing X-ray spectra and low-frequency lag-energy spectra. Keep captions, alternative text and figure-viewer descriptions consistent with these selections. Both images retain the original pixels and scientific labels. Version queries on their inline and enlarged URLs refresh browser caches after replacement.

The preceding full-figure release is preserved in codex/backup-before-figure-crops-2026-12-01 at commit 34a728d04b70c6b2f32e950d22de2708e52fce3f.

The current downloadable CV is the author-supplied December 8, 2026 PDF, served at assets/Yerong_XU_CV.pdf. All primary CV links use ?v=20261208 to refresh cached copies. The inflow News item is dated December 8, 2026, marked PUBLISHED · A&A LETTERS, and uses “Read the paper” with the published A&A article URL. November 24 remains its historical acceptance date in Research.

