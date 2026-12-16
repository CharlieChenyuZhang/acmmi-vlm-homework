# When does a vision-language model need fine-tuning?

**MIT ACMMI · Homework 9** · [Open the notebook](ACMMI_VLM_Homework.ipynb)

Suppose a vision-language model gives a plausible answer about a photograph but overlooks a small detail. Did the question leave room for interpretation, or did the model miss something it needed to see? This lab gives students a way to investigate that distinction before committing to a training run.

The exercise compares three ways to ask **Qwen2.5-VL-3B-Instruct** about the same four held-out images. The team builds the data. Each student makes an individual comparison and explains what changed.

## Teaching design

I designed this assignment as a teaching assistant for MIT's Affective Computing and Multimodal Interaction course in 2025. The team exercise gives students a shared reason to care about the data. The individual evaluation then asks each person to defend a choice of evidence. The [notebook](ACMMI_VLM_Homework.ipynb) places reading and reflection before the hands-on steps so students can make a prediction about what adaptation will change before inspecting the outputs.

## Design the comparison before opening a GPU session

1. Assemble at least 20 examples from the team project. Pair each image with a question whose answer can be checked from the image.
2. Set aside four images for the individual evaluation. Keep nearby crops, duplicates and answers from those images out of the tuning examples.
3. Write down the reference answer and the detail that would justify it. Decide how to treat partial answers before seeing model output.
4. Keep the images and underlying questions fixed. Record the precise prompt used for each condition so another reader can distinguish a wording change from an adapter effect.

## A worksheet for one held-out image

Imagine a picture of a shelf with three clearly visible mugs and a cup printed on the box behind them. The question is “How many physical mugs are on the shelf?” This invented example illustrates a possible counting error.

| Condition | What changes | What to record |
|---|---|---|
| Baseline | Use the original question and base model | Count and supporting observation |
| Revised prompt | Ask the base model to distinguish objects from depictions | Did the extra instruction resolve the ambiguity? |
| LoRA adapter | Load the trained adapter and repeat the comparison with matched wording | Did the error persist, disappear or change? |

If the revision alone fixes an error, that example gives little evidence for the extra cost of adapting the model. If an adapter improves one answer but breaks another, keep both cases in the write-up. Four images make individual failures easy to inspect and population-level conclusions fragile.

## Notebook map

Steps 0 and 1 cover the environment and dataset. Steps 2 and 3 establish the baseline and revise the prompt. Steps 4 and 5 train and reload the adapter for evaluation. Read the reflection questions alongside the comparison table. A useful submission includes the original answers as well as the student's interpretation.

## Inspect the assignment offline

```sh
python3 check_lab.py
```

The [structure check](check_lab.py) reads the notebook as JSON. The current file contains 19 cells, the six stages in order and the expected model identifier. This command needs only Python's standard library. Running the training cells separately requires suitable hardware and can incur GPU charges. The repository supplies an assignment and illustrative output. A benchmark score would require a larger, independently selected evaluation set.

[Chenyu Zhang](https://www.chenyuzhang.com/) · [More projects](https://www.chenyuzhang.com/#home)
