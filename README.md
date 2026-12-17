# Was it the prompt or the fine-tuning?

**MIT Affective Computing and Multimodal Interaction · Homework 9 · 2025**

[Read the assignment](ACMMI_VLM_Homework.ipynb) · [Open in Colab](https://colab.research.google.com/github/thechenyuzhang/acmmi-vlm-homework/blob/main/ACMMI_VLM_Homework.ipynb) · [Assigned reading by Bordes et al.](https://arxiv.org/abs/2405.17247)

As a teaching assistant, I designed this lab around a mistake that is easy to make on a first training run. A student sees a better answer after fine-tuning, but they also changed the question. Which change deserves the credit?

I put reading and prediction ahead of the GPU work. Teams assemble **at least 20 examples** from a project they know well. Each student then compares **three conditions on the same four held-out images** with Qwen2.5-VL-3B-Instruct. Building the data together leaves each learner responsible for an individual judgment about the evidence.

![Keep four held-out images fixed across the baseline, revised prompt and LoRA conditions.](docs/project-overview.png)

## A worksheet for one held-out image

Imagine a picture of a shelf with three clearly visible mugs and a cup printed on the box behind them. The question is “How many physical mugs are on the shelf?” This invented example illustrates a possible counting error.

| Condition | What changes | What to record |
|---|---|---|
| Baseline | Use the original question and base model | Count and supporting observation |
| Revised prompt | Ask the base model to distinguish objects from depictions | Did the extra instruction resolve the ambiguity? |
| LoRA adapter | Load the trained adapter and repeat the comparison with matched wording | Did the error persist, disappear or change? |

If the revision alone fixes an error, that example gives little evidence for the extra cost of adapting the model. If an adapter improves one answer but breaks another, keep both cases in the write-up. Four images make individual failures easy to inspect and population-level conclusions fragile.

## What a persuasive submission shows

For each image, keep the reference answer, the prompt, the model response and the visual detail that resolves the question. In the mug example, a student could count the handles and explain which belong to a picture on the box. A correct number without supporting evidence leaves open the possibility of a lucky guess.

A useful final paragraph picks one success and one failure. If the revised prompt and adapter both fix the same mistake, explain why the extra training cost might be hard to justify for that task.

<details>
<summary>Plan the comparison and follow the six notebook stages</summary>

1. Assemble at least 20 examples from the team project. Pair each image with a question whose answer can be checked from the image.
2. Set aside four images for the individual evaluation. Keep nearby crops, duplicates and answers from those images out of the tuning examples.
3. Write down the reference answer and the detail that would justify it. Decide how to treat partial answers before seeing model output.
4. Keep the images and underlying questions fixed. Record the precise prompt used for each condition so another reader can distinguish a wording change from an adapter effect.

Steps 0 and 1 cover the environment and dataset. Steps 2 and 3 establish the baseline and revise the prompt. Steps 4 and 5 train and reload the adapter for evaluation. Read the reflection questions alongside the comparison table. A useful submission includes the original answers as well as the student's interpretation.

</details>

<details>
<summary>Check the notebook without running training</summary>

```sh
python3 check_lab.py
```

The [structure check](check_lab.py) reads the notebook as JSON. The current file contains 19 cells, the six stages in order and the expected model identifier. This command needs only Python's standard library. Running the training cells separately requires suitable hardware and can incur GPU charges. The repository supplies an assignment and illustrative output. A benchmark score would require a larger, independently selected evaluation set.

</details>

[Chenyu Zhang](https://www.chenyuzhang.com/) · [More projects](https://www.chenyuzhang.com/#home)
