import json, sys, uuid
from datetime import datetime

def read_input(path):
    if path.endswith(".txt") or path.endswith(".eml"):
        return open(path, encoding="utf-8").read()
    raise NotImplementedError("docx/xlsx — в следующей итерации")

def mock_llm_extract(text):
    return [
        {"order": 1, "action": "create_segment", "fields": {"segment_name": "КС-001"}},
        {"order": 2, "action": "create_tariff", "fields": {"inn": "7700000000", "tariff_ref": "Часть 1, 1.2.1.1"}}
    ]

def tools_enrich(ops):
    for op in ops:
        if op["action"] == "create_tariff":
            op["fields"]["tariff_ref"] = op["fields"].get("tariff_ref", "Часть 1, 1.2.1.1")
    return ops

def validate(envelope):
    errors = []
    if not envelope.get("operations"):
        errors.append("operations пуст")
    for op in envelope["operations"]:
        if "order" not in op or "action" not in op:
            errors.append(f"операция без order/action: {op}")
    return errors

def build_envelope(text):
    ops = tools_enrich(mock_llm_extract(text))
    env = {
        "request_id": str(uuid.uuid4()),
        "source": {"format": "txt", "received_at": datetime.utcnow().isoformat() + "Z"},
        "operations": ops,
        "confidence": 0.85,
        "warnings": [],
        "source_refs": {}
    }
    errs = validate(env)
    if errs:
        env["warnings"].extend(errs)
    return env

if __name__ == "__main__":
    path = sys.argv[1]
    text = read_input(path)
    env = build_envelope(text)
    print(json.dumps(env, ensure_ascii=False, indent=2))
