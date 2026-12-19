<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-dark.svg">
    <img src="assets/readme/hero-light.svg" alt="Text Summarizer: long text in, one sentence out" width="100%">
  </picture>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-16181d?style=flat-square" alt="Python">
  <img src="https://img.shields.io/badge/Transformers-16181d?style=flat-square" alt="Transformers">
  <img src="https://img.shields.io/badge/Gradio-16181d?style=flat-square" alt="Gradio">
</p>

<p align="center">Paste an article, get the gist. Runs on your own machine.</p>

> **In:** Donald John Trump (born June 14, 1946) is an American politician, media personality, and businessman who is the 47th president of the United States…
>
> **Out:** Donald Trump is the 47th president of the United States, previously serving as the 45th president from 2017 to 2021.

<details>
<summary><b>Run it locally</b></summary>

<br>

`model_path` in `textsummary.py` points at a folder on my machine. Set it to `sshleifer/distilbart-xsum-12-6` first, and the model downloads itself.

```bash
git clone https://github.com/Tushar-exists/Text-Summarizer_PT.git
cd Text-Summarizer_PT
pip install torch tensorboard -r installation/requirements.txt
cd text-summarization
python textsummary.py
```

</details>

---

<p align="center"><sub>Built by <a href="https://github.com/Tushar-exists">Tushar Kumar Bhushan</a> · MIT licence</sub></p>
