# December 2026 round

On 24 December 2026 we read the same 99 pages again with 35 systems: new model versions, new
versions of the document products, and Nebula Frontier as it runs in production. July's fourteen
systems stay in the table for comparison. All scores use the answer key of 2026-12.

## Results

- **Published setting** (GPT-5.4-mini answers, Gemini 3.5 Flash scores): Nebula Frontier has the
  highest score, 96.1. It is statistically tied with Claude Opus 5.6 (95.7), Claude Sonnet 5.6
  (95.3) and GPT-6.1 Sol (95.2).
- **Second setting** (Gemini 3.5 Flash answers, GPT-5.4-mini scores): Azure Content Understanding
  has the highest score, 95.8. It is ahead of Nebula Frontier (94.9) by 0.9 points [0.2, 1.7],
  which is more than the noise. Nebula Frontier is tied with twelve other systems there.
- In July the best other document product, Azure Document Intelligence, was 5.9 points behind
  Nebula Frontier. In December Azure Content Understanding is 1.6 points behind in the published
  setting and ahead in the second.
- Reducto went from 86.6 in July to 93.7 (r-1 latest), and LlamaParse from 66.2 to 93.2 (Agentic
  Plus).
- Gaps of about one point between the leading systems are within the noise or close to it.

| # | System | Read | Overall [95% CI] | Text & tables | Charts | Second setting | Nebula Frontier (Dec) minus system | same, second setting |
|--:|---|---|---|--:|--:|--:|---|---|
| 1 | **Nebula Frontier** | Dec 2026 | 96.1 [95.1, 97.0] | 95.6 | 98.8 | 94.9 | - | - |
| 2 | Claude Opus 5.6 § | Dec 2026 | 95.7 [94.6, 96.8] | 95.2 | 99.0 | 94.7 | +0.3 [-0.5, +1.2] tie | +0.2 [-0.7, +1.1] tie |
| 3 | Claude Sonnet 5.6 § | Dec 2026 | 95.3 [94.3, 96.4] | 94.7 | 99.3 | 94.5 | +0.7 [-0.1, +1.5] tie | +0.4 [-0.5, +1.3] tie |
| 4 | GPT-6.1 Sol | Dec 2026 | 95.2 [93.9, 96.4] | 95.1 | 95.9 | 94.3 | +0.9 [+0.0, +1.8] tie | +0.6 [-0.3, +1.5] tie |
| 5 | Fable 5 § | Jul 2026 | 95.2 [94.0, 96.3] | 94.7 | 98.1 | 94.4 | +0.9 [+0.1, +1.7] | +0.5 [-0.4, +1.3] tie |
| 6 | Gemini 4 Carbon § | Dec 2026 | 95.1 [93.9, 96.1] | 94.5 | 98.1 | 94.6 | +1.0 [+0.1, +2.0] | +0.3 [-0.5, +1.2] tie |
| 7 | Mistral 5 Flash | Dec 2026 | 95.0 [93.8, 96.2] | 94.7 | 97.1 | 94.3 | +1.0 [+0.1, +1.9] | +0.6 [-0.4, +1.6] tie |
| 8 | **Nebula Frontier** | Jul 2026 | 95.0 [93.8, 96.1] | 95.0 | 94.7 | 94.2 | +1.1 [+0.1, +2.0] | +0.6 [-0.4, +1.7] tie |
| 9 | Claude Fable 5.2 § | Dec 2026 | 95.0 [93.8, 96.2] | 94.3 | 99.0 | 93.9 | +1.1 [+0.1, +2.0] | +1.0 [+0.1, +1.8] |
| 10 | GPT-5.6 Sol | Jul 2026 | 94.9 [93.7, 96.0] | 94.5 | 97.1 | 93.6 | +1.1 [+0.2, +2.2] | +1.3 [+0.2, +2.4] |
| 11 | GPT-6.3 Astra | Dec 2026 | 94.9 [93.8, 96.0] | 94.3 | 98.3 | 94.8 | +1.2 [+0.2, +2.1] | +0.1 [-0.6, +0.7] tie |
| 12 | Gemini 3.8 Flash § | Dec 2026 | 94.9 [93.6, 96.0] | 94.4 | 97.3 | 94.4 | +1.2 [+0.3, +2.1] | +0.5 [-0.6, +1.5] tie |
| 13 | GPT-6.2 Sol | Dec 2026 | 94.8 [93.6, 96.0] | 94.1 | 99.0 | 94.1 | +1.2 [+0.3, +2.3] | +0.8 [+0.0, +1.7] tie |
| 14 | Gemini 4 Neon § | Dec 2026 | 94.6 [93.3, 95.8] | 93.8 | 98.8 | 94.6 | +1.5 [+0.6, +2.4] | +0.3 [-0.5, +1.1] tie |
| 15 | Gemini 3.1 Pro § | Jul 2026 | 94.5 [93.1, 95.8] | 94.0 | 97.1 | 94.2 | +1.6 [+0.4, +2.9] | +0.6 [-0.6, +2.2] tie |
| 16 | Azure Content Understanding | Dec 2026 | 94.5 [93.1, 95.7] | 94.0 | 97.1 | 95.8 | +1.6 [+0.4, +2.9] | -0.9 [-1.7, -0.2] |
| 17 | Mistral Large 4 | Dec 2026 | 94.3 [92.7, 95.8] | 93.5 | 98.8 | 92.6 | +1.8 [+0.7, +2.9] | +2.3 [+0.8, +3.9] |
| 18 | Mistral 5 Nano | Dec 2026 | 94.1 [92.8, 95.4] | 94.0 | 94.7 | 93.8 | +1.9 [+1.0, +2.9] | +1.1 [+0.1, +2.2] |
| 19 | Reducto r-1 latest | Dec 2026 | 93.7 [92.2, 95.1] | 93.6 | 94.4 | 93.4 | +2.3 [+1.2, +3.6] | +1.5 [+0.2, +3.0] |
| 20 | Reducto r-1 | Dec 2026 | 93.5 [92.0, 94.9] | 93.7 | 92.3 | 93.3 | +2.6 [+1.2, +4.0] | +1.6 [+0.4, +2.7] |
| 21 | LlamaParse Agentic Plus | Dec 2026 | 93.2 [91.7, 94.6] | 93.1 | 93.7 | 93.4 | +2.8 [+1.5, +4.3] | +1.5 [+0.4, +2.8] |
| 22 | Mistral OCR 4.1, pictures described | Dec 2026 | 89.4 [86.9, 91.7] | 91.6 | 76.3 | 88.6 | +6.7 [+4.4, +9.1] | +6.3 [+3.8, +9.2] |
| 23 | LlamaParse Agentic | Dec 2026 | 89.3 [86.9, 91.6] | 89.3 | 89.9 | 88.1 | +6.7 [+4.8, +8.9] | +6.8 [+4.6, +9.5] |
| 24 | Google Layout Parser 3.5 | Dec 2026 | 89.2 [86.5, 91.7] | 91.1 | 78.5 | 90.3 | +6.8 [+4.4, +9.6] | +4.6 [+2.1, +7.6] |
| 25 | Azure Document Intelligence | Jul 2026 | 89.1 [86.5, 91.4] | 92.5 | 69.1 | 88.2 | +7.0 [+4.6, +9.6] | +6.7 [+4.4, +9.3] |
| 26 | **Nebula Sovereign** | Jul 2026 | 88.1 [85.1, 90.7] | 90.0 | 77.3 | 85.7 | +8.0 [+5.4, +10.9] | +9.2 [+6.3, +12.6] |
| 27 | LlamaParse Cost-effective | Dec 2026 | 86.7 [83.6, 89.4] | 88.8 | 74.6 | 84.8 | +9.3 [+6.8, +12.3] | +10.1 [+7.4, +13.3] |
| 28 | Reducto | Jul 2026 | 86.6 [83.4, 89.5] | 89.3 | 70.8 | 86.4 | +9.5 [+6.7, +12.7] | +8.5 [+5.4, +11.9] |
| 29 | Reducto r-1 mini | Dec 2026 | 86.5 [83.3, 89.4] | 91.1 | 60.1 | 85.3 | +9.5 [+6.7, +12.8] | +9.6 [+6.5, +13.1] |
| 30 | AWS Textract | Dec 2026 | 84.8 [81.9, 87.5] | 88.3 | 64.0 | 86.6 | +11.3 [+8.7, +14.1] | +8.3 [+5.8, +10.9] |
| 31 | Google Layout Parser 4.0 | Dec 2026 | 84.4 [79.8, 88.4] | 87.4 | 66.7 | 84.9 | +11.7 [+7.6, +16.4] | +10.0 [+5.9, +14.8] |
| 32 | MinerU 4.5 | Dec 2026 | 84.3 [80.7, 87.7] | 87.7 | 65.0 | 82.4 | +11.7 [+8.4, +15.4] | +12.5 [+8.9, +16.5] |
| 33 | Google Layout Parser 3.8 | Dec 2026 | 84.2 [79.9, 87.9] | 87.3 | 65.9 | 84.9 | +11.9 [+8.1, +16.3] | +10.0 [+6.1, +14.5] |
| 34 | LlamaParse Fast | Dec 2026 | 84.1 [80.9, 87.1] | 88.3 | 59.9 | 84.6 | +11.9 [+9.0, +15.2] | +10.3 [+7.4, +13.6] |
| 35 | Ministral 3 14B | Dec 2026 | 83.2 [80.0, 86.2] | 85.6 | 69.3 | 79.3 | +12.9 [+10.0, +16.0] | +15.6 [+12.4, +19.1] |
| 36 | Reducto r-1 mini latest | Dec 2026 | 82.6 [78.4, 86.4] | 89.7 | 41.1 | 80.2 | +13.5 [+9.7, +17.7] | +14.7 [+10.5, +19.4] |
| 37 | Qwen3-VL-32B (base) | Jul 2026 | 81.5 [77.8, 84.9] | 81.4 | 82.4 | 78.5 | +14.5 [+11.1, +18.3] | +16.4 [+12.8, +20.3] |
| 38 | olmOCR | Jul 2026 | 79.4 [75.8, 82.8] | 85.1 | 46.4 | 77.7 | +16.7 [+13.3, +20.3] | +17.2 [+13.4, +21.1] |
| 39 | Mistral Medium 3.5 | Dec 2026 | 79.3 [76.1, 82.3] | 81.8 | 64.7 | 74.2 | +16.8 [+13.6, +20.1] | +20.7 [+17.1, +24.4] |
| 40 | PaddleOCR-VL 1.8 | Dec 2026 | 78.6 [73.7, 82.9] | 84.6 | 44.0 | 76.9 | +17.5 [+13.2, +22.4] | +18.0 [+13.2, +23.5] |
| 41 | Mistral Small 4 | Dec 2026 | 78.4 [74.9, 81.8] | 80.8 | 64.5 | 75.6 | +17.6 [+14.4, +21.0] | +19.2 [+15.8, +22.8] |
| 42 | Marker 2.2 | Dec 2026 | 75.5 [71.0, 79.7] | 84.0 | 26.6 | 72.8 | +20.5 [+16.3, +25.2] | +22.1 [+17.5, +27.1] |
| 43 | Mistral OCR | Jul 2026 | 74.3 [68.7, 79.2] | 83.2 | 22.2 | 73.2 | +21.8 [+16.7, +27.4] | +21.7 [+16.5, +27.5] |
| 44 | Mistral OCR 4.1 | Dec 2026 | 74.2 [68.6, 79.1] | 83.4 | 20.8 | 72.8 | +21.9 [+16.9, +27.6] | +22.1 [+16.7, +28.0] |
| 45 | Docling 2.159 | Dec 2026 | 70.8 [65.1, 75.9] | 79.9 | 18.4 | 68.9 | +25.2 [+20.0, +31.0] | +26.0 [+20.6, +32.0] |
| 46 | Marker | Jul 2026 | 70.3 [64.5, 75.6] | 79.4 | 17.6 | 68.9 | +25.7 [+20.4, +31.7] | +26.0 [+20.4, +32.3] |
| 47 | Docling | Jul 2026 | 66.5 [60.9, 71.7] | 75.0 | 17.1 | 63.9 | +29.5 [+24.2, +35.3] | +31.0 [+25.4, +37.0] |
| 48 | LlamaParse | Jul 2026 | 66.2 [61.2, 71.0] | 71.8 | 34.1 | 61.0 | +29.8 [+25.2, +34.8] | +33.8 [+29.0, +38.9] |
| 49 | AWS Textract | Jul 2026 | 20.5 [17.4, 23.7] | 21.0 | 17.4 | 12.0 | +75.6 [+72.2, +78.8] | +82.9 [+79.9, +85.8] |

Overall = all 1,408 scored questions; Charts = the 207 mapping questions on chart pages; Text &
tables = the rest. The first three score columns are the published setting. Intervals are 95%
cluster bootstraps over pages; differences are paired per page, and "tie" means that the interval
includes zero. § marks the model families that helped write the gold answers (Gemini for text and
tables, Claude for charts), all human-reviewed.

## Second run

On 29 December 2026 we ran six of the leading systems again in the published setting: new conversions,
new answers, new scores. Gemini 4 Hydrogen was added in this run.

| System | First run | Second run | First run's pages, scored again | Nebula Frontier's lead, second run | Nebula Frontier's lead, both runs averaged |
|---|--:|--:|--:|---|---|
| **Nebula Frontier** | 96.1 | 95.7 | 95.8 | - | - |
| Claude Opus 5.6 § | 95.7 | 94.7 | 94.6 | +1.0 [-0.0, +2.0] | +0.7 [-0.1, +1.4] |
| Claude Sonnet 5.6 § | 95.3 | 94.9 | - | +0.8 [-0.2, +1.8] | +0.8 [+0.2, +1.4] |
| GPT-6.1 Sol | 95.2 | 94.9 | - | +0.8 [-0.1, +1.7] | +0.8 [+0.2, +1.5] |
| Mistral 5 Flash | 95.0 | 94.5 | - | +1.1 [+0.1, +2.2] | +1.1 [+0.4, +1.8] |
| Azure Content Understanding | 94.5 | 93.9 | - | +1.8 [+0.7, +2.9] | +1.7 [+0.7, +2.8] |
| Gemini 4 Hydrogen § | - | 94.7 | - | +0.9 [+0.0, +1.8] | - |

- All six scored lower than in the first run, by 0.4 to 1.1 points. Nebula Frontier has the highest score
  in both.
- Part of this comes from the scoring. We scored the first run's pages again, unchanged: Nebula Frontier went
  from 96.1 to 95.8, and Claude Opus 5.6 from 95.7 to 94.6. Most of the difference is in questions where
  GPT-5.4-mini worded its answer differently. The vendors reported the same model names on both days, and we
  do not know the cause.
- Compare scores only within one run. Gemini 4 Hydrogen's 94.7 does not belong in the table above.
- Averaged over both runs, Nebula Frontier's lead over Claude Opus 5.6 is within the noise. Its lead over the
  other four is 0.8 to 1.7 points, more than the noise.
- In the second setting Gemini 4 Hydrogen scores 95.0. The other six were not run again there. A page costs
  about $0.032 at list prices ($1.50 and $7.50 per million tokens).
- We also tried Gemini Helium with the same prompt and Google's default settings. It reached its output limit
  on 13 of the 59 pages we sent, so we stopped, and it has no score.

## GPT-6.1 Terra and GPT-6 Luna

On 28 December 2026 we read the same 99 pages with two cheaper OpenAI models, with the same prompt as the
other VLM APIs and OpenAI's default settings.

| System | Overall [95% CI] | Text & tables | Charts | Second setting [95% CI] |
|---|---|--:|--:|---|
| GPT-6.1 Terra | 94.7 [93.5, 95.9] | 94.3 | 97.3 | 94.3 [93.1, 95.5] |
| GPT-6 Luna | 93.5 [92.1, 94.9] | 94.0 | 90.6 | 93.2 [91.5, 94.7] |

- They were scored on a different day from both runs above. The systems we ran twice moved by 0.4 to 1.1
  points between days, so small gaps to the tables above mean nothing.
- On charts Luna scores 90.6, against 97.3 for Terra.
- A page costs about $0.0108 with Terra ($1 and $5 per million tokens) and $0.0016 with Luna ($0.10 and
  $0.50). This includes OpenAI's charge for storing input in its cache, which the price table below leaves out.

## Price per page

What one page costs a customer, in US dollars before tax, at public list prices on 24 December 2026.

| System | Overall | Price per page | How it is priced |
|---|--:|--:|---|
| **Nebula Frontier** | 96.1 | $0.0062 | ¥1 per page, at ¥161.8 to the dollar |
| Claude Opus 5.6 | 95.7 | $0.0605 | 5,109 input and 2,001 output tokens, at $4 and $20 per million |
| Claude Sonnet 5.6 | 95.3 | $0.0343 | 5,109 input and 2,413 output tokens, at $2 and $10 per million |
| GPT-6.1 Sol | 95.2 | $0.0256 | 3,251 input and 1,907 output tokens, at $2 and $10 per million |
| Gemini 4 Carbon | 95.1 | $0.0919 | 1,327 input and 4,332 output tokens, at $4 and $20 per million |
| Mistral 5 Flash | 95.0 | $0.0045 | 2,305 input and 6,765 output tokens, at $0.21 and $0.6 per million |
| Claude Fable 5.2 | 95.0 | $0.1430 | 5,109 input and 2,552 output tokens, at $8 and $40 per million |
| GPT-6.3 Astra | 94.9 | $0.1122 | 3,251 input and 2,155 output tokens, at $8 and $40 per million |
| Gemini 3.8 Flash | 94.9 | $0.0097 | 1,300 input and 2,328 output tokens, at $0.75 and $3.75 per million; the price doubles on 1 January 2027 |
| GPT-6.2 Sol | 94.8 | $0.0209 | 3,251 input and 1,439 output tokens, at $2 and $10 per million |
| Gemini 4 Neon | 94.6 | $0.0752 | 1,327 input and 4,746 output tokens, at $3 and $15 per million |
| Azure Content Understanding | 94.5 | $0.0300 | Estimate: page charge plus GPT-6.1 Sol tokens |
| Mistral Large 4 | 94.3 | $0.0185 | 2,365 input and 8,015 output tokens, at $0.7 and $2.1 per million |
| Mistral 5 Nano | 94.1 | $0.0031 | 2,305 input and 9,410 output tokens, at $0.105 and $0.3 per million |
| Reducto r-1 latest | 93.7 | $0.0100 | Per page |
| Reducto r-1 | 93.5 | $0.0100 | Per page |
| LlamaParse Agentic Plus | 93.2 | $0.03125 | Per page |
| Mistral OCR 4.1, pictures described | 89.4 | $0.0050 | Per page |
| LlamaParse Agentic | 89.3 | $0.0125 | Per page |
| Google Layout Parser 3.5 | 89.2 | $0.0100 | Per page |
| LlamaParse Cost-effective | 86.7 | $0.00375 | Per page |
| Reducto r-1 mini | 86.5 | $0.0010 | Per page |
| AWS Textract | 84.8 | $0.0150 | Per page |
| Google Layout Parser 4.0 | 84.4 | $0.0100 | Per page |
| MinerU 4.5 | 84.3 | $0.0016 | Self-hosted: 6.9 seconds a page on a server at $0.8536 an hour |
| Google Layout Parser 3.8 | 84.2 | $0.0100 | Per page |
| LlamaParse Fast | 84.1 | $0.00125 | Per page |
| Ministral 3 14B | 83.2 | $0.0007 | 2,365 input and 1,292 output tokens, at $0.2 and $0.2 per million |
| Reducto r-1 mini latest | 82.6 | $0.0010 | Per page |
| Mistral Medium 3.5 | 79.3 | $0.0115 | 2,377 input and 1,059 output tokens, at $1.5 and $7.5 per million |
| PaddleOCR-VL 1.8 | 78.6 | $0.0008 | Self-hosted: 3.5 seconds a page on a server at $0.8536 an hour |
| Mistral Small 4 | 78.4 | $0.0009 | 2,377 input and 997 output tokens, at $0.15 and $0.6 per million |
| Marker 2.2 | 75.5 | $0.0018 | Self-hosted: 7.7 seconds a page on a server at $0.8536 an hour |
| Mistral OCR 4.1 | 74.2 | $0.0040 | Per page |
| Docling 2.159 | 70.8 | $0.0008 | Self-hosted: 3.2 seconds a page on a server at $0.8536 an hour |

Token counts are the averages that each API reported over the 99 pages, with the settings of this round. A
denser page or a longer prompt costs more. We did not save the token usage of Azure Content
Understanding, so its price is an estimate.

For the four self-hosted tools, the price is the server's cost only; check each tool's licence before commercial
use. We timed them on 29 December 2026 on the same 99 pages, one page at a time, on a Google Cloud server with
an NVIDIA L4 (g2-standard-8, $0.8536 an hour on demand). Set-up and idle time are not included. MinerU's time
includes its start-up, less than a minute in all. Processing several pages at once or renting another server changes these prices.
Their scores still come from the December run on our own computers.

July's systems are not in this table because their usage was not recorded; Azure
Document Intelligence cost $0.0100 per page when we read the pages again in December.

The same numbers are in `experiments/2026-12/prices.csv`.

## Limits and disclosures

- **Nebula's prompt was tuned on this benchmark.** In July we improved Nebula Frontier's
  conversion prompt over several rounds, using scores on these questions to decide what to keep.
  The changes were general transcription rules, and they raised its score from 93.5
  (`nebula_staging_sol_wp`) to 94.4 (`nebula_staging_tuned_v6`) on July's answer key. Production
  still uses those rules. We did not adjust the other systems this way. The VLM APIs all got one
  shared conversion prompt, the one in `scripts/reocr_irprompt_vlm_images.py`.
- **Some versions can change.** Mistral 5 Flash and Mistral 5 Nano were public previews when we
  read the pages, and Reducto's two "latest" names point to whatever version is current. Their
  scores are for 24 December 2026.
- **Settings change the score.** Mistral OCR 4.1 scores 74.2 with its default settings and 89.4
  with picture descriptions on. LlamaParse scores from 84.1 (Fast) to 93.2 (Agentic Plus),
  depending on the tier. Azure Content Understanding calls a model that the customer
  chooses; we chose GPT-6.1 Sol. Every version and setting is in
  `experiments/2026-12/systems.json`.
- Google Layout Parser 3.8 was a release candidate.
- Azure Document Intelligence was read again in December and returned the same output as in July
  on every page, so its July row still holds. The other July rows were not read again.
- The benchmark covers 99 pages of Japanese investor-relations material, and most systems read them
  once. Scores on other documents or languages can differ.

## Data, and how to repeat it

`experiments/2026-12/{reader}/{system}.jsonl` has every answer, in the same format as
`experiments/v3/`. The answers were scored by both judges with the answer key of July. The 40
scored questions whose gold answer changed in the 2026-12 key were then scored again, by the
setting's own judge only (Gemini 3.5 Flash for GPT-5.4-mini's answers, and the reverse). The other
judge's score is left out of those rows, and changed questions that are still in review have no
score. Gemini 3.5 Flash was called on Vertex AI. `experiments/2026-12-second-run/` has the second run in the
same format, and `first_run_pages_scored_again/` in it has the two systems scored again.
`experiments/2026-12-28-openai-models/` has GPT-6.1 Terra and GPT-6 Luna.

```bash
python scripts/results_2026_12.py     # recomputes the table and experiments/2026-12/results.json
python scripts/second_run_2026_12.py  # recomputes the second run's table
python scripts/openai_models_2026_12.py  # recomputes the GPT-6.1 Terra and GPT-6 Luna table
python scripts/convert_2026_12.py     # the exact calls that read the pages (your own API keys)
```

Corrections: contact@ur-ai.net.
