# Coding rules for the removed records (title and abstract only)

Code each record from its title and abstract only. Do not look up the full text or other sources.

## Field 1: paradigm (of the method the study proposes)

Allowed values (exact strings):

- `multi-agent`: several LLM agents work on the same input (debate, roles, voting among LLM agents).
- `LLM agent`: one LLM that plans, calls tools (for example web search, retrieval it controls), reads the results and decides the next step.
- `SLM`: an open-weight generative (decoder) language model of up to about 14 billion parameters used as the detector (for example Llama-7B, Mistral-7B, Qwen-7B fine-tuned or prompted). Encoder models such as BERT and RoBERTa are NOT SLMs.
- `LLM`: a large generative language model (for example GPT-3.5, GPT-4, ChatGPT, or a generative model whose size is not stated as 14B or less) makes the prediction, by prompting, fine-tuning or retrieval-augmented generation.
- `transformer`: a transformer encoder (BERT, RoBERTa, XLNet, ViT, CLIP encoders and similar) is a defining component of the detector, alone or combined with other neural layers.
- `deep learning`: other neural models (CNN, RNN, LSTM, GRU, attention networks without a pretrained transformer encoder, graph neural networks, autoencoders, VAEs, adversarial networks).
- `traditional ML`: hand-crafted or engineered features with classical classifiers (SVM, logistic regression, naive Bayes, random forest, decision trees, gradient boosting, k-NN), or classical statistical or propagation models without neural networks.
- `other/NI`: a detection study whose detector belongs to none of the classes above (for example matrix factorisation, rule-based or graph-theoretic source identification, crowdsourcing schemes), or whose detector cannot be identified from the abstract.
- `not a detection study`: the record clearly does not report an automated detector of fake news, misinformation, disinformation, rumors or claim veracity (for example surveys, reviews, position papers, studies of human belief or sharing behaviour, fake reviews, bots or fake accounts, deepfake faces without a news-veracity task, stance detection without veracity labels).

Order rule when several components appear: take the FIRST class in this order that defines the proposed method:
several LLM agents (`multi-agent`) > one LLM agent (`LLM agent`) > an SLM as detector (`SLM`) > an LLM that makes the prediction (`LLM`) > a fine-tuned transformer encoder (`transformer`) > other neural models (`deep learning`) > hand-crafted features with classical classifiers (`traditional ML`).

- An LLM that only supplies rationales, augmented data or features to another detector does not make the record `LLM`; code the detector that makes the prediction. Several LLM agents define the class even when a trained model makes the final prediction.
- Attack and audit studies are coded by the model the study proposes; if it proposes none, by the detector it attacks or audits.
- Benchmark or dataset papers with baseline experiments, and comparative studies, are coded by the method the authors present as their proposal or main finding; if the abstract names only a range of baselines, code the most advanced class in the order above that the abstract names; if none is named, `other/NI`.
- If the abstract does not say which model the proposed method uses, code `other/NI`.

## Field 2: task

Allowed values: `fake news`, `rumor`, `multimodal misinformation`, `claim verification`, `other`.

- `rumor`: rumor detection, rumor veracity or rumor early detection, usually on social media threads.
- `multimodal misinformation`: the detector uses images or video together with text (or images or video alone) to detect fake news or misinformation.
- `claim verification`: fact-checking of individual claims against evidence (FEVER-style, retrieval of evidence, fact verification).
- `fake news`: text-based (or text plus social context) detection of fake news, misinformation or disinformation articles or posts that is not one of the above.
- `other`: anything else, including all records coded `not a detection study`, unless a task above clearly applies.

## Field 3: basis

One line (at most about 25 words) naming the words of the title or abstract that justify the paradigm code.
