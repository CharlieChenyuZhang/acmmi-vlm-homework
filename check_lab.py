"""Check assignment structure and model references without running notebook code."""
import json
from pathlib import Path

lab = json.loads(Path("ACMMI_VLM_Homework.ipynb").read_text())
cells = lab["cells"]
instructions = "\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "markdown")
code = "\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "code")
positions = [instructions.index(f"# Step {i}:") for i in range(6)]
if positions != sorted(positions) or "Qwen/Qwen2.5-VL-3B-Instruct" not in code:
    raise ValueError("Check model ID and assignment sequence")
print(f"{len(cells)} cells, six ordered stages, Qwen2.5-VL-3B-Instruct")
