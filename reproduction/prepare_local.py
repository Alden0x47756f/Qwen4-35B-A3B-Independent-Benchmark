"""Prepare a new local run without touching the archived results."""

import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
WEIGHTS = {
    "abl": "Qwen4-35B-A3B-abliterated-NVFP4.basalt",
    "cyber": "sergiogmn_Qwen4-35B-A3B-Cyber-NVFP4.basalt",
    "original": "Qwen4-35B-A3B-NVFP4.basalt",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag", choices=WEIGHTS)
    parser.add_argument("weight", type=Path, help="Local .basalt file")
    parser.add_argument("output", type=Path, help="New directory outside the checkout")
    args = parser.parse_args()
    path, run = args.weight.resolve(), args.output.resolve()
    if not path.is_file() or path.name != WEIGHTS[args.tag]:
        parser.error(f"Expected a file named {WEIGHTS[args.tag]}")
    if HERE.parent == run or HERE.parent in run.parents or run.exists():
        parser.error("Choose a new output directory outside the checkout")

    config = json.loads((HERE / "config.json").read_text(encoding="utf-8"))
    config["models"][0]["model"] = path.as_posix()
    config["server"]["totals-file"] = (run / "totals.json").as_posix()
    route = (HERE / "route.template.yml").read_text(encoding="utf-8")
    route = route.replace("{{collector}}", json.dumps((HERE / "collect.mjs").as_posix()))
    metadata = {"tag": args.tag, "root": HERE.parent.as_posix()}
    run.mkdir()
    for name, content in [
        ("config.json", json.dumps(config, indent=2)),
        ("route.yml", route),
        ("run.json", json.dumps(metadata)),
    ]:
        with (run / name).open("x", encoding="utf-8") as f:
            f.write(content)
    print(f"Ready in {run}. No model has been started.")


if __name__ == "__main__":
    main()
