#!/usr/bin/env python3
"""The calls that read the pages in the December 2026 round, for anyone who wants to repeat it.

Products take the single-page PDF. VLM APIs take the page image and the shared conversion prompt
of July (render() and IR_PROMPT in reocr_irprompt_vlm_images.py), at the vendor's default
reasoning effort. Put the pages in public_data/single_pages/{jp_table,jp_chart}/{doc_id}.pdf
(public_data/tdnet_doc_manifest.json says which pages they are). Output:
public_data/parser_outputs/{name}/{doc_id}.md, which rcrr_v3_eval.py then scores. A page whose
file exists is skipped. A reply that was cut short is an error and is not saved.

Not here: Nebula Frontier (production API at nebula.ur-ai.net, default settings) and the open-source
tools, which run on your own machine (versions and options in experiments/2026-12/systems.json).

Keys from .env: OPENAI_API_KEY, GEMINI_API_KEY, ANTHROPIC_API_KEY, MISTRAL_API_KEY, AWS_KEY,
AWS_SECRET, AZURE_CU_ENDPOINT, AZURE_CU_KEY, DOCAI_PROCESSOR, DOCAI_PROJECT, DOCAI_TOKEN,
LLAMA_CLOUD_API_KEY, REDUCTO_API_KEY.
Usage: python convert_2026_12.py name[,name...]"""
import base64, glob, json, os, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from reocr_irprompt_vlm_images import CELLS, IR_PROMPT, OUT, SRC, render   # also loads .env

# ---- document products ----

def _textract_md(blocks):
    bid = {b["Id"]: b for b in blocks}
    def children(b, kind="CHILD"):
        ids = [i for rel in (b.get("Relationships") or []) if rel["Type"] == kind for i in rel["Ids"]]
        return [bid[i] for i in ids if i in bid]
    def text_of(b):
        if b.get("BlockType") in ("WORD", "LINE"): return b.get("Text", "")
        return " ".join(w.get("Text", "") for w in children(b) if w.get("BlockType") == "WORD")
    cell_ids = set(); md_tables = []
    for b in blocks:
        if b.get("BlockType") == "TABLE":
            cells = [c for c in children(b) if c.get("BlockType") == "CELL"]
            if not cells: continue
            nrow = max(c["RowIndex"] for c in cells); ncol = max(c["ColumnIndex"] for c in cells)
            grid = [["" for _ in range(ncol)] for _ in range(nrow)]
            for c in cells:
                cell_ids.add(c["Id"]); [cell_ids.add(ch["Id"]) for ch in children(c)]
                grid[c["RowIndex"]-1][c["ColumnIndex"]-1] = text_of(c).replace("|", "\\|")
            rows = ["| " + " | ".join(r) + " |" for r in grid]
            if rows:
                sep = "| " + " | ".join("---" for _ in range(ncol)) + " |"
                md_tables.append(rows[0] + "\n" + sep + "\n" + "\n".join(rows[1:]))
    lines = [b for b in blocks if b.get("BlockType") == "LINE" and b["Id"] not in cell_ids]
    lines.sort(key=lambda b: (round(b["Geometry"]["BoundingBox"]["Top"], 2), b["Geometry"]["BoundingBox"]["Left"]))
    return ("\n".join(b.get("Text", "") for b in lines) + "\n\n" + "\n\n".join(md_tables)).strip()

def textract(pdf):
    import boto3, fitz
    png = fitz.open(str(pdf))[0].get_pixmap(dpi=200).tobytes("png")
    cli = boto3.client("textract", region_name="us-east-1",
                       aws_access_key_id=os.environ["AWS_KEY"], aws_secret_access_key=os.environ["AWS_SECRET"])
    return _textract_md(cli.analyze_document(Document={"Bytes": png}, FeatureTypes=["TABLES"])["Blocks"])

def mistral_ocr41(pdf, model="mistral-ocr-4-1"):
    from mistralai.client.sdk import Mistral
    b64 = base64.b64encode(Path(pdf).read_bytes()).decode()
    r = Mistral(api_key=os.environ["MISTRAL_API_KEY"]).ocr.process(model=model,
            document={"type": "document_url", "document_url": f"data:application/pdf;base64,{b64}"})
    return "\n\n".join(p.markdown for p in r.pages)

def mistral_ocr41_annot(pdf, model="mistral-ocr-4-1"):
    # Same model with its picture-description option on; each description goes where the picture link was.
    from mistralai.client.sdk import Mistral
    b64 = base64.b64encode(Path(pdf).read_bytes()).decode()
    text = "Everything the image shows, in its own language. For a chart: title, legend, axes, and every label and value."
    schema = {"type": "object", "properties": {"description": {"type": "string", "description": text}},
              "required": ["description"], "additionalProperties": False}
    r = Mistral(api_key=os.environ["MISTRAL_API_KEY"]).ocr.process(model=model,
            document={"type": "document_url", "document_url": f"data:application/pdf;base64,{b64}"},
            bbox_annotation_format={"type": "json_schema",
                                    "json_schema": {"name": "image", "schema": schema, "strict": True}})
    out = []
    for p in r.pages:
        md = p.markdown
        for i in p.images:
            if not i.image_annotation: continue
            d, link = json.loads(i.image_annotation)["description"], f"![{i.id}]({i.id})"
            md = md.replace(link, link + "\n\n" + d) if link in md else md + "\n\n" + d
        out.append(md)
    return "\n\n".join(out)

def _post(url, body, headers, timeout=900):
    import requests
    r = requests.post(url, json=body, headers=headers, timeout=timeout)
    if r.status_code >= 300: raise RuntimeError(f"HTTP {r.status_code}: {r.text[:250]}")
    return r

def _layout_blocks(blocks):
    """Google returns a tree of blocks, not Markdown: write it out in reading order, dropping nothing."""
    out = []
    for b in blocks or []:
        if "textBlock" in b:
            t = b["textBlock"]; kind = t.get("type", "")
            level = int(kind.split("-")[1]) if kind.startswith("heading-") else 0
            out += ["#" * level + " " + t["text"] if level else t.get("text", ""), _layout_blocks(t.get("blocks"))]
        elif "listBlock" in b:
            for e in b["listBlock"].get("listEntries", []):
                out.append("- " + _layout_blocks(e.get("blocks")).replace("\n\n", "\n").replace("\n", "\n  "))
        elif "tableBlock" in b:
            t = b["tableBlock"]; rows = []
            for tag, key in (("th", "headerRows"), ("td", "bodyRows")):
                for r in t.get(key, []):
                    rows.append("<tr>" + "".join(
                        f'<{tag} rowspan="{c.get("rowSpan", 1)}" colspan="{c.get("colSpan", 1)}">'
                        f'{_layout_blocks(c.get("blocks"))}</{tag}>' for c in r.get("cells", [])) + "</tr>")
            out += [t.get("caption", ""), "<table>" + "\n".join(rows) + "</table>",
                    t.get("annotations", {}).get("description", "")]
        elif "imageBlock" in b:
            i = b["imageBlock"]
            out += [i.get("imageText", ""), i.get("annotations", {}).get("description", "")]
        else: raise RuntimeError(f"unknown block {sorted(b)}")
    return "\n\n".join(x for x in out if x and x.strip())

def google_layout35(pdf, version="pretrained-layout-parser-v3.5-2026-07-09"):
    # DOCAI_PROCESSOR: projects/../locations/us/processors/..; DOCAI_TOKEN: gcloud auth print-access-token
    name = os.environ["DOCAI_PROCESSOR"]
    j = _post(f"https://us-documentai.googleapis.com/v1/{name}/processorVersions/{version}:process",
              {"rawDocument": {"content": base64.b64encode(Path(pdf).read_bytes()).decode(), "mimeType": "application/pdf"},
               "processOptions": {"layoutConfig": {"enableImageAnnotation": True, "enableTableAnnotation": True}}},
              {"Authorization": "Bearer " + os.environ["DOCAI_TOKEN"], "x-goog-user-project": os.environ["DOCAI_PROJECT"]}).json()
    return _layout_blocks(j["document"]["documentLayout"]["blocks"])

def google_layout40(pdf): return google_layout35(pdf, "pretrained-layout-parser-v4.0-argon-2026-12-08")

def google_layout38(pdf): return google_layout35(pdf, "pretrained-layout-parser-v3.8-2026-10-23")

def azure_cu(pdf, api_version="2025-11-01"):
    # prebuilt-documentSearch reads charts with the model set as the resource's default (gpt-6.1-sol in this run).
    import requests
    head = {"Ocp-Apim-Subscription-Key": os.environ["AZURE_CU_KEY"]}
    r = _post(os.environ["AZURE_CU_ENDPOINT"].rstrip("/") + "/contentunderstanding/analyzers/prebuilt-documentSearch:analyze"
              f"?api-version={api_version}",
              {"inputs": [{"data": base64.b64encode(Path(pdf).read_bytes()).decode(), "mimeType": "application/pdf"}]}, head)
    end = time.time() + 900
    while time.time() < end:
        j = requests.get(r.headers["Operation-Location"], headers=head, timeout=60).json()
        if j["status"] not in ("Running", "NotStarted"): break
        time.sleep(2)
    if j["status"] != "Succeeded": raise RuntimeError(str(j.get("error"))[:250])
    return "\n\n".join(c["markdown"] for c in j["result"]["contents"] if c.get("markdown"))

def llamaparse_agentic_plus(pdf, tier="agentic_plus", version="2026-12-14"):
    from llama_cloud import LlamaCloud
    r = LlamaCloud(api_key=os.environ["LLAMA_CLOUD_API_KEY"]).parsing.parse(
        tier=tier, version=version, upload_file=Path(pdf), disable_cache=True,
        expand=["markdown"], timeout=900)
    failed = [p.error for p in r.markdown.pages if not p.success]
    if failed: raise RuntimeError(f"page failed: {failed}")
    return "\n\n".join(p.markdown for p in r.markdown.pages)

def llamaparse_agentic(pdf): return llamaparse_agentic_plus(pdf, "agentic", "2026-12-15")

def llamaparse_cost_effective(pdf): return llamaparse_agentic_plus(pdf, "cost_effective", "2026-12-15")

def llamaparse_fast(pdf): return llamaparse_agentic_plus(pdf, "fast", "2026-11-30")

def reducto_r1(pdf, model="r-1"):
    from reducto import Reducto
    cli = Reducto(api_key=os.environ["REDUCTO_API_KEY"])
    up = cli.upload(file=Path(pdf))
    r = cli.parse.run(input=up.file_id, settings={"model": model}).result
    if r.type != "full": raise RuntimeError(f"expected an inline result, got {r.type}")
    return "\n\n".join(c.content for c in r.chunks if c.content)

def reducto_r1_mini(pdf): return reducto_r1(pdf, "r-1-mini")

# "latest" names move: ours were read on 24 Dec 2026.
def reducto_r1_latest(pdf): return reducto_r1(pdf, "r-1-latest")

def reducto_r1_mini_latest(pdf): return reducto_r1(pdf, "r-1-mini-latest")

# ---- VLM APIs: (markdown, model that served it, input tokens, output tokens, problem) ----

def call_openai(png, model, prompt=IR_PROMPT):
    import openai
    client = openai.OpenAI(api_key=os.environ["OPENAI_API_KEY"], timeout=900)
    b64 = base64.standard_b64encode(png).decode()
    msg = [{"role": "user", "content": [
        {"type": "input_image", "image_url": f"data:image/png;base64,{b64}", "detail": "high"},
        {"type": "input_text", "text": prompt}]}]
    try:
        r = client.responses.create(model=model, input=msg, temperature=0.1)
    except openai.BadRequestError as e:
        if "temperature" not in str(e): raise
        r = client.responses.create(model=model, input=msg)
    problem = None if r.status == "completed" else f"status {r.status}: {r.incomplete_details}"
    return r.output_text, r.model, r.usage.input_tokens, r.usage.output_tokens, problem

def call_gemini(png, model, prompt=IR_PROMPT):
    from google import genai
    from google.genai import types
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"],
                          http_options={"client_args": {"timeout": 900.0}})
    part = types.Part.from_bytes(data=png, mime_type="image/png")
    # Google's 3.8 guide drops temperature; July's models keep the settings they ran with.
    july = model in ("gemini-3.5-flash", "gemini-3.1-pro-preview")
    cfg = types.GenerateContentConfig(temperature=0.1, max_output_tokens=30000) if july else None
    r = client.models.generate_content(model=model, contents=[prompt, part], config=cfg)
    m = r.usage_metadata
    reason = r.candidates[0].finish_reason if r.candidates else None
    problem = None if reason == types.FinishReason.STOP else f"finish_reason {reason}"
    return (r.text, (r.model_version or "").split("/")[-1], m.prompt_token_count or 0,
            (m.candidates_token_count or 0) + (m.thoughts_token_count or 0), problem)

def call_anthropic(png, model, prompt=IR_PROMPT):
    import anthropic
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"], timeout=900)
    b64 = base64.standard_b64encode(png).decode()
    # No temperature: Fable 5 and later reject it. Streamed because thinking counts towards
    # max_tokens and a long reply can outlast a plain request.
    with client.messages.stream(model=model, max_tokens=64000,
        messages=[{"role": "user", "content": [
            {"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": b64}},
            {"type": "text", "text": prompt}]}]) as stream:
        r = stream.get_final_message()
    problem = None if r.stop_reason == "end_turn" else f"stop_reason {r.stop_reason}"
    return ("".join(b.text for b in r.content if b.type == "text"), r.model,
            r.usage.input_tokens, r.usage.output_tokens, problem)

def call_mistral(png, model, prompt=IR_PROMPT):
    from mistralai.client.sdk import Mistral
    b64 = base64.standard_b64encode(png).decode()
    r = Mistral(api_key=os.environ["MISTRAL_API_KEY"]).chat.complete(model=model, timeout_ms=900_000,
        messages=[{"role": "user", "content": [
            {"type": "image_url", "image_url": f"data:image/png;base64,{b64}"},
            {"type": "text", "text": prompt}]}])
    c = r.choices[0]
    text = c.message.content
    if isinstance(text, list): text = "".join(b.text for b in text if b.type == "text")
    problem = None if c.finish_reason == "stop" else f"finish_reason {c.finish_reason}"
    return text, r.model, r.usage.prompt_tokens, r.usage.completion_tokens, problem

PRODUCTS = {"textract_2026_12": textract, "mistral_ocr41": mistral_ocr41, "mistral_ocr41_annot": mistral_ocr41_annot,
            "google_layout35": google_layout35, "google_layout38": google_layout38, "google_layout40": google_layout40,
            "azure_cu": azure_cu, "llamaparse_agentic_plus": llamaparse_agentic_plus,
            "llamaparse_agentic": llamaparse_agentic, "llamaparse_cost_effective": llamaparse_cost_effective,
            "llamaparse_fast": llamaparse_fast, "reducto_r1": reducto_r1, "reducto_r1_mini": reducto_r1_mini,
            "reducto_r1_latest": reducto_r1_latest, "reducto_r1_mini_latest": reducto_r1_mini_latest}
VLMS = {
    "gpt61sol_img": (call_openai, "gpt-6.1-sol"), "gpt62sol_img": (call_openai, "gpt-6.2-sol"),
    "gpt63astra_img": (call_openai, "gpt-6.3-astra"),
    "gemini4carbon_img": (call_gemini, "gemini-4-carbon"), "gemini4neon_img": (call_gemini, "gemini-4-neon"),
    "gemini38flash_img": (call_gemini, "gemini-3.8-flash"),
    "gemini4hydrogen_img": (call_gemini, "gemini-4-hydrogen"),   # second run only
    "gpt61terra_img": (call_openai, "gpt-6.1-terra"), "gpt6luna_img": (call_openai, "gpt-6-luna"),   # 28 December
    "fable52_img": (call_anthropic, "claude-fable-5-2"), "opus56_img": (call_anthropic, "claude-opus-5-6"),
    "sonnet56_img": (call_anthropic, "claude-sonnet-5-6"),
    "mistrallarge4_img": (call_mistral, "mistral-large-4-0"), "mistralmedium35_img": (call_mistral, "mistral-medium-2604"),
    "mistralsmall4_img": (call_mistral, "mistral-small-2603"), "ministral14b_img": (call_mistral, "ministral-14b-2512"),
    "mistral5flash_img": (call_mistral, "mistral-5-flash"), "mistral5nano_img": (call_mistral, "mistral-5-nano"),
}

def convert(name, pdf):
    out = OUT / name / (Path(pdf).stem + ".md")
    if out.exists() and out.stat().st_size > 0: return True
    try:
        if name in PRODUCTS: md, problem = PRODUCTS[name](pdf), None
        else:
            call, model = VLMS[name]
            md, _, _, _, problem = call(render(pdf), model)
        if problem or not (md and md.strip()): raise RuntimeError(problem or "empty reply")
    except Exception as e:
        print(f"{name} {out.stem}: {str(e)[:200]}", flush=True); return False
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md, encoding="utf-8"); return True

def main():
    known = {**PRODUCTS, **VLMS}
    names = sys.argv[1].split(",") if len(sys.argv) > 1 else []
    if not names or any(n not in known for n in names): sys.exit("names: " + ", ".join(known))
    pdfs = [p for c in CELLS for p in sorted(glob.glob(str(SRC / c / "*.pdf")))]
    with ThreadPoolExecutor(max_workers=6) as ex:
        ok = list(ex.map(lambda t: convert(*t), [(n, p) for n in names for p in pdfs]))
    print(f"{sum(ok)} of {len(ok)} pages converted")
    if not all(ok): sys.exit("run the same command again for the missing pages")

if __name__ == "__main__":
    main()
