<p align="center">
  <img src="assets/branding/solver-in-the-loop.svg" alt="Solver-in-the-Loop logo" width="320">
</p>

<h1 align="center">A Survey of Symbolic Solver Integration for Large Language Model Reasoning</h1>

<p align="center">
  Yishuai Geng · Guohui Xiao · Guilin Qi · Tianxing Wu · Peifeng Zhang · Xinshuo Ma · Xujie Han
</p>

<div align="center">

**1,459 studies · January 2020–October 2026**

[Project homepage](https://yishuaigeng.github.io/Solver-in-the-Loop-Survey/) · Paper · coming soon · [Classified papers](papers/README.md) · [Full catalogue](papers/catalogue.md) · [Citation](#citation)

</div>

## Survey overview

How do large language models use symbolic solvers, and what can a solver result establish? The survey organizes the literature around five overlapping roles and compares reported outcomes across tasks, models, and computational budgets. It examines when a successful formal check supports a claim about the original task. [Survey framework](docs/taxonomy.md) · [Evaluation and reliability](analysis/README.md)

<p align="center">
  <a href="assets/figures/overview.png"><img src="assets/figures/overview.png" alt="Overview of the five roles that symbolic solvers play in language-model reasoning" width="860"></a>
</p>

## Solver evolution

<p align="center">
  <a href="assets/figures/solver-evolution.png"><img src="assets/figures/solver-evolution.png" alt="Timeline of symbolic solvers and their integration into language-model systems" width="860"></a>
</p>

**Browse by solver role**

[Symbolic solving](papers/roles/symbolic-solving.md) · [Verification](papers/roles/verification.md) · [Diagnosis and repair](papers/roles/diagnosis-repair.md) · [Search control](papers/roles/search-control.md) · [Learning supervision](papers/roles/learning-supervision.md)

## Research materials

| Looking for | Open |
| --- | --- |
| Manuscript sections and companion materials | [Reading guide](manuscript/README.md) |
| Included studies and metadata | [Study catalogue](papers/catalogue.md) · [CSV](data/papers.csv) · [JSON](data/papers.json) · [Data dictionary](data/schema.md) |
| A named method or cited paper | [Method index](docs/method-index.md) · [499 manuscript references](references/README.md) · [BibTeX](references/references.bib) |
| Evaluation tasks and benchmark resources | [Benchmark guide](analysis/benchmarks.md) · [Analysis downloads](analysis/README.md#downloads-and-coverage) |
| Search scope and study selection | [Review methodology](docs/methodology.md) · [Screening and selection counts](docs/review-flow.md) · [Snapshot metadata](data/snapshot.json) |
| Artwork from the manuscript | [All figures in manuscript order](assets/README.md) |

## Citation

Cite the companion repository when using its catalogue, data, or figures.

```bibtex
@misc{geng2026solvers_companion,
  author = {Yishuai Geng and Guohui Xiao and Guilin Qi and Tianxing Wu and Peifeng Zhang and Xinshuo Ma and Xujie Han},
  title = {Solver-in-the-Loop: A Survey of Symbolic Solver Integration for Large Language Model Reasoning — Companion Repository},
  year = {2026},
  howpublished = {GitHub repository},
  url = {https://github.com/YishuaiGeng/Solver-in-the-Loop-Survey}
}
```

For a specific catalogue snapshot, include its Git commit or access date. [Citation metadata](CITATION.cff)

## Contributing

For paper suggestions or corrections, include the public source and a page or section supporting the proposed change. [Issue forms](https://github.com/YishuaiGeng/Solver-in-the-Loop-Survey/issues/new/choose) · [Contribution guide](CONTRIBUTING.md)

[License](LICENSE) · [Figure credits](assets/README.md)
