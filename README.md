# RCRR Benchmark — how much *meaning* survives document conversion?

Companion repository for the Ur AI technical report
**“Which document conversion systems preserve the meaning of Japanese IR materials?”**
(https://ur-ai.net/blog/rcrr-technical-report / Japanese: https://ur-ai.net/ja/blog/rcrr-technical-report).

RCRR (reading-comprehension recovery) measures document-conversion quality by outcome:
after a page is converted to Markdown, can an AI reader still answer validated questions
that a human answers from the original page? 14 systems in the primary comparison
(results for every scored configuration are included here), 99 real Japanese IR pages,
1,408 validated questions.

Two of the fourteen systems are Ur AI's own product, Nebula, in its two deployment
configurations: **Nebula Frontier** (frontier orchestration: a frontier VLM API, in
this July run the GPT-5.6 generation, inside Ur AI's conversion pipeline with whole-page
conversion and PDF text-layer fusion; live at
https://nebula.ur-ai.net) and **Nebula Sovereign** (fully self-hosted, fine-tuned: a
fine-tuned Qwen3-VL-32B served on customer-controlled GPUs). API documentation:
https://ocr.ur-ai.net/docs.

**New: the December 2026 round.** 35 systems on the same pages and questions, with July's
fourteen beside them: [`RESULTS_2026-12.md`](RESULTS_2026-12.md). The rest of this README
describes the July 2026 report.

## Input conditions

Frontier VLM APIs are evaluated on **page-image inputs** (300-dpi renders): real-world
workloads involve PDFs over 100 pages and multiple files at once, so per-page image
conversion is the practical deployment mode. These systems carry the `_img` suffix in
the data files. For reference, the same VLMs measured through **vendor PDF-file
ingestion** carry the `_ir` suffix (e.g. GPT-5.6 Sol scores 95.4 via PDF ingestion vs
94.9 on images); both conditions are fully included so the effect of the input path is
itself verifiable. OCR products (Azure DI, Mistral OCR, ...) use their native PDF
ingestion — that is their deployment mode.

## Headline results: the primary comparison (answer key of 2026-12, see below)

| # | System | Overall | Text & tables | Charts |
|---|--------|--------:|--------------:|-------:|
| 1 | Fable 5 (VLM API, image input) §| 95.2 | 94.7 | 98.1 |
| 2 | **Nebula Frontier (Ur AI orchestration)** ¹ | **95.0** | **95.0** | 94.7 |
| 3 | GPT-5.6 Sol (VLM API, image input) | 94.9 | 94.5 | 97.1 |
| 4 | Gemini 3.1 Pro (VLM API, image input) § | 94.5 | 94.0 | 97.1 |
| 5 | Azure Document Intelligence | 89.1 | 92.5 | 69.1 |
| 6 | **Nebula Sovereign (Ur AI, self-hosted, fine-tuned)** ¹ | 88.1 | 90.0 | 77.3 |
| 7 | Reducto | 86.6 | 89.3 | 70.8 |
| 8 | Qwen3-VL-32B (base) | 81.5 | 81.4 | 82.4 |
| 9 | olmOCR | 79.4 | 85.1 | 46.4 |
| 10 | Mistral OCR | 74.3 | 83.2 | 22.2 |
| 11 | Marker | 70.3 | 79.4 | 17.6 |
| 12 | Docling | 66.5 | 75.0 | 17.1 |
| 13 | LlamaParse | 66.2 | 71.8 | 34.1 |
| 14 | AWS Textract | 20.5 | 21.0 | 17.4 |

¹ Data files (see mapping below). § Gold-provenance family: the benchmark's gold answers
were authored with Gemini 3.1 Pro (text & tables) and Fable 5 (charts) assistance, all
human-reviewed. Scores of those families are reported with this provenance disclosed
(report §3); Fable 5's chart score is the chart-gold author's own and should be read as
a reference ceiling.

Statistical framing (paired per-page cluster bootstrap, 95% intervals): Nebula Frontier
vs Fable 5 is -0.2 [-1.2, +0.8], vs GPT-5.6 Sol +0.1 [-1.1, +1.2], vs Gemini 3.1 Pro
+0.5 [-0.8, +1.9] — all statistical ties; vs Azure DI +5.9 [+3.7, +8.4], significant.
Nebula Sovereign vs Azure DI overall is -1.0 [-4.0, +1.8], a statistical tie.
Fine-tuning effect (Sovereign vs base Qwen3-VL-32B): +6.6 [+2.6, +10.6] overall, +8.6 on
text & tables.

Overall = all 1,408 scored questions; Charts = the mapping questions on chart pages
(207); Text & tables = the rest. `python scripts/headline_v3.py` recomputes this table
and the intervals from the included per-question results.

## Answer-key fix (2026-12)

Page-by-page checks against the source pages found 50 questions whose gold answer
disagreed with the page or whose wording allowed two answers. Each change is listed in
`public_data/key_fix_2026-12.json` with the question, the old and new gold, and its kind:
18 notation (e.g. the page prints △ where the gold wrote ▲), 10 arithmetic, 10 gold
answers that were wrong, 3 that were incomplete, 6 questions with two readings printed
on the page (the gold now gives both), and 3 flawed questions excluded. 42 of the 50
were scored questions and 8 were in review; the scored set goes from 1,410 to 1,408.

Only the gold changed. The questions, the conversions and the stored reader answers are
as before. Every stored answer to the 47 questions that kept a gold answer (all systems,
both readers) was judged again by both judges with the same v3.1 rubric
(`scripts/rejudge_key_fix.py`; old and new scores per answer in
`experiments/v3/key_fix_2026-12_rejudge.jsonl`). All Gemini 3.5 Flash scores in that file
are from 24 and 28 December 2026, with the served model recorded as `gemini-3.5-flash`.
The fourteen systems' overall scores rise by 0.2 to 1.0 points, and no paired comparison
above changes between tie and significant. The technical report gives the numbers before
this fix.

## Data-file mapping (`experiments/v3/{reader}/{system}.jsonl`)

| File key | System |
|---|---|
| `nebula_staging_tuned_v6` | **Nebula Frontier** (published configuration) |
| `nebula` | **Nebula Sovereign** |
| `qwen32b_base` | Qwen3-VL-32B base (fine-tuning baseline) |
| `fable5_img`, `gpt56sol_img`, `gemini31pro_img`, `gemini35flash_img`, `gpt55_img`, `gpt54mini_img`, `gpt52_img` | VLM APIs, image-input condition |
| `fable5_ir`, `gpt56sol_ir`, `gemini31pro_ir`, `gemini35flash_ir`, `gpt55_ir`, `gpt54mini_ir`, `gpt52_ir` | the same VLMs, vendor PDF-ingestion condition (reference) |
| `azure_di`, `mistral_ocr`, `reducto`, `llamaparse`, `textract`, `docling`, `marker`, `olmocr` | OCR products / open-source converters |
| `nebula_cloud` | previous-generation Nebula Frontier (GPT-5.2 backend, whole-page) |
| `nebula_staging_sol_wp` | Frontier pipeline ablation: untuned prompt, whole-page |
| `nebula_staging_tuned` | Frontier pipeline ablation: intermediate prompt (chart rules only) |
| `nebula_staging_sol` | Frontier pipeline ablation: region-crop (bbox) pipeline. Internal ablation only: on 12/100 pages a handwriting-detection path re-OCRed one region via a Gemini model, so this run does not satisfy the backend-independence constraint the published configurations meet. Included for completeness. |

Published configuration: GPT-5.4-mini reader × Gemini 3.5 Flash judge (chosen so no model
family both authors gold answers and reads documents; see report §3). Per-question outputs
for both readers and both judges are included in full for transparency, so the complete
reader × judge grid is derivable by third parties.

## What's here

```
public_data/qa*/            questions + gold answers (validated; human-reviewed mapping sets)
public_data/qa_v3_manifest.json   which questions are kept/excluded and why
public_data/key_fix_2026-12.json  the 2026-12 answer-key changes
public_data/tdnet_doc_manifest.json  the 99 source pages (securities code + page)
experiments/v3/{reader}/{system}.jsonl   per-question answers + both judges' scores
experiments/controls/       fairness audits (2 model families), contamination control,
                            judge-calibration pilot
experiments/2026-12/        the December 2026 round: answers, scores, versions, results
experiments/2026-12-second-run/  six leading systems run again, and Gemini 4 Hydrogen
experiments/2026-12-28-openai-models/  GPT-6.1 Terra and GPT-6 Luna
scripts/                    the full evaluation harness
```

## Verify the published numbers (offline, no API keys)

```bash
pip install -r requirements.txt
python scripts/headline_v3.py         # the headline table and paired comparisons above
python scripts/analyze_v3.py          # all reader x judge configs and question subsets
python scripts/results_2026_12.py     # the December 2026 round (RESULTS_2026-12.md)
python scripts/second_run_2026_12.py  # its second run
python scripts/openai_models_2026_12.py  # GPT-6.1 Terra and GPT-6 Luna
```

## Re-run the evaluation (your own API keys)

`scripts/rcrr_v3_eval.py` re-scores any system from its Markdown conversions
(`OPENAI_API_KEY`, `GEMINI_API_KEY` in `.env`). To evaluate a NEW conversion system,
produce `parser_outputs/<name>/<doc_id>.md` for the 99 pages and run the harness; it is
auto-discovered. `scripts/reocr_irprompt_vlm_images.py` reproduces the image-input VLM
conversions (`ANTHROPIC_API_KEY` additionally required for Fable 5);
`scripts/reocr_irprompt_vlm.py` reproduces the PDF-ingestion condition.
`scripts/convert_2026_12.py` has the calls of the December 2026 round.

## Source documents

The 99 pages are single pages from publicly available corporate disclosure filings
published via TDnet (Tokyo Stock Exchange). We do not redistribute the source PDFs;
`public_data/tdnet_doc_manifest.json` identifies each page (securities code + page
number), and the filings are retrievable from public disclosure archives. Questions,
gold answers, and model answers contain short factual excerpts from these public filings,
included for evaluation and research purposes. Copyright and all other rights in the
source documents belong to their respective issuers and other rights holders. Removal
or correction requests: contact@ur-ai.net.

## Acknowledgements

Nebula Sovereign is fine-tuned from Qwen3-VL-32B, an open-weights model by the Qwen
team (Alibaba Cloud); the base model is also evaluated here in unmodified form. We
thank the Qwen team and the maintainers of every system evaluated. All model and
product names are trademarks of their respective owners and appear solely for factual
benchmarking.

## License & citation

Code and data are released under the Apache License 2.0 (see `LICENSE`). Source
documents remain the property of their issuers (see Source documents above).

> Ur AI (2026). *RCRR: a meaning-survival benchmark for Japanese document AI.*
> https://ur-ai.net/blog/rcrr-technical-report
