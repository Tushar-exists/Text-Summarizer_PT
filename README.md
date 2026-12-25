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

The first run downloads the model, so it takes a while.

```bash
git clone https://github.com/Tushar-exists/Text-Summarizer_PT.git
cd Text-Summarizer_PT
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py     # http://127.0.0.1:7860
```

</details>

---

<p align="center"><sub>Built by <a href="https://github.com/Tushar-exists">Tushar Kumar Bhushan</a> · MIT licence</sub></p>
