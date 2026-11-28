#!/usr/bin/env python3
"""Extract text user prompts from a local Harness session; never dump tools/reasoning.

Usage: python3 tools/export_harness.py /path/session.v4.jsonl.zstd --output reviewed-export
Only input path and output folder are required. No network access or credentials.
Review output before committing. Supports plain JSONL and zstd via zstdcat.
"""
import argparse
import ipaddress
import json
import re
import subprocess
from pathlib import Path


def redact(text):
    text = re.sub(r"-----BEGIN [^-]*(?:PRIVATE KEY|CERTIFICATE)-----.*?-----END [^-]+-----", "<REDACTED_PEM>", text, flags=re.S)
    text = re.sub(r"vless://[^\s<>]+", "<REDACTED_VLESS_URI>", text)
    text = re.sub(r"(?i)([?&](?:code|token|access_token|refresh_token|id_token|state)=)[^\s&#]+", r"\1<REDACTED>", text)
    text = re.sub(r"(?im)^.*(?:authorization\s*:|set-cookie\s*:|cookie\s*:).*$", "<REDACTED_AUTH_HEADER>", text)
    text = re.sub(r"(?i)((?:api[_ -]?key|private[_ -]?key|client[_ -]?secret|access[_ -]?token|refresh[_ -]?token|password|DEEPSEEK_API_KEY)[\"']?\s*[:=]\s*[\"']?)[^\s,\"'}]+", r"\1<REDACTED>", text)
    text = re.sub(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b", "<AWS_ACCESS_KEY_ID>", text)
    text = re.sub(r"\b[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}\b", "<UUID>", text)
    text = re.sub(r"\b(?:i|sg|vpc|subnet|vol|eipalloc|eipassoc)-[0-9a-f]{8,}\b", "<AWS_RESOURCE_ID>", text)
    text = re.sub(r"(?<=:)\d{12}(?=:)", "<AWS_ACCOUNT_ID>", text)
    text = re.sub(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", "<EMAIL>", text)
    def replace_ip(match):
        try:
            value = ipaddress.ip_address(match.group())
        except ValueError:
            return match.group()
        return str(value) if value.is_loopback or str(value) == "0.0.0.0" else "<IP_ADDRESS>"
    text = re.sub(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", replace_ip, text)
    text = re.sub(r"(?i)(\b(?:DUID|serial(?: number)?)\s*[:=]\s*)[^\s,;]+", r"\1<DEVICE_ID>", text)
    return text


def records(path):
    if path.suffix == ".zstd":
        proc = subprocess.Popen(["zstdcat", str(path)], stdout=subprocess.PIPE, text=True)
        stream = proc.stdout
    else:
        proc = None
        stream = path.open(encoding="utf-8")
    try:
        for line in stream:
            if line.strip():
                yield json.loads(line)
    finally:
        stream.close()
        if proc and proc.wait() != 0:
            raise RuntimeError("zstdcat failed; no complete export can be claimed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Output directory must not already exist; keep earlier exports intact")
    prompts = []
    seen_ids = set()
    for record in records(args.session):
        event = record.get("event", record)
        data = event.get("data", {})
        msg = data if event.get("type") == "user/message" and data.get("role") == "user" else data.get("message", event.get("message", {}))
        # Only explicit user-role messages. Never infer role from arbitrary tool records.
        if not isinstance(msg, dict) or msg.get("role") != "user":
            continue
        identity = msg.get("id") or event.get("id")
        if identity and identity in seen_ids:
            continue
        source = msg.get("source", {})
        if isinstance(source, dict) and source.get("kind") and source["kind"] != "user":
            continue
        parts = msg.get("content", [])
        if isinstance(parts, str):
            text = parts
        elif isinstance(parts, list):
            text = "\n".join(p.get("text", "") for p in parts if isinstance(p, dict) and p.get("type") == "text")
        else:
            continue
        if not text.strip():
            continue
        if identity:
            seen_ids.add(identity)
        prompts.append({"index": len(prompts) + 1, "text": redact(text)})
    if not prompts:
        raise SystemExit("No explicit user-role text messages found. Inspect schema locally; do not publish raw logs.")
    args.output.mkdir(parents=True, mode=0o700)
    (args.output / "user-prompts.redacted.json").write_text(json.dumps(prompts, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    md = "# Harness user prompts — redacted draft\n\nManual review required before publication. Tool outputs and reasoning excluded.\n\n"
    md += "\n\n".join(f"## H{x['index']:03}\n\n" + "\n".join("> " + line for line in x["text"].splitlines()) for x in prompts)
    (args.output / "user-prompts.redacted.md").write_text(md + "\n", encoding="utf-8")
    print(f"Extracted {len(prompts)} text user prompts. Manually review the output before committing.")


if __name__ == "__main__":
    main()
