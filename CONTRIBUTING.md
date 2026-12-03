# Contributing to open-power / 参与贡献指南

Thank you for helping keep **open-power** concise, accurate, and up to date!

感谢你帮助 **open-power** 保持精简、准确和时效性！

---

## Curation Standards / 收录标准

Every entry in `open-power` is **100% manually vetted** and periodically reviewed. To keep this index useful for real-world technology selection, submissions should meet the following criteria:

1. **Clear Open-Source or Open-Weights License**: The project must publish an explicit license (e.g., MIT, Apache 2.0, BSD, GPL/AGPL/LGPL, or a documented open-weights community/research license).
2. **Active & Production-Relevant**: Prefer actively maintained projects with clear engineering value, distinct capabilities, or ecosystem adoption over thin wrappers or abandoned repos.
3. **Neutral, Factual Summary**: Describe what the project does, its key technical capabilities, and supported platforms/protocols objectively — avoid marketing hype or subjective claims.
4. **Active Pruning Policy**: Outdated, superseded, or unmaintained projects may be removed or replaced during periodic reviews. All changes are recorded in [CHANGELOG.md](CHANGELOG.md).

---

## How to Submit a Project / 如何提交推荐

### Option 1: Open an Issue (Recommended for Quick Suggestions)

Use the [Project Submission form](https://github.com/skys-mission/open-power/issues/new?template=submit-project.yml) to recommend a project, or the [Update / Pruning form](https://github.com/skys-mission/open-power/issues/new?template=update-or-prune.yml) to report broken links, license changes, or outdated entries.

### Option 2: Submit a Pull Request

When submitting a Pull Request, please follow this checklist:

1. **Keep Bilingual Parity**: Update **both** [README.md](README.md) (English) and [README_zh.md](README_zh.md) (Simplified Chinese).
2. **Follow the Unified Table Format**:
   - Put the bold linked project name in the **first column** (`[**ProjectName**](https://...)`).
   - Match the existing columns of the target section.
3. **Verify Upstream License**:
   - Confirm the license directly from the upstream repository or model card.
   - Link the license cell to `#protocol-document-links` (in `README.md`) and `#Protocol-document-link` (in `README_zh.md`).
   - If the license is not yet listed in the **License Source Links / 许可证原文链接** table, add it to both files with its official URL.
4. **Update Table of Contents (if adding a new section)**:
   - Maintain strict heading hierarchy (only one `<h1>` per README; top-level categories use `##`).
   - Keep TOC anchors valid in both `README.md` and `README_zh.md`.
5. **One Topic per PR**: Submitting one project (or one cohesive category update) per PR makes manual review faster and cleaner.
