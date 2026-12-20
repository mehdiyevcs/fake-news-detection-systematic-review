# Eligibility criteria (verbatim from the review protocol, Sections 2.2, 2.5 and 2.6)

## 2.2. Eligibility Criteria

A study was included if it met all the following criteria:

- E1: it was published in a peer-reviewed journal or a refereed conference between 2010 and 2026.
- E2: it was written in English.
- E3: it reported an original empirical study with a quantitative evaluation of an automated detector; this includes new methods, benchmark datasets with baseline experiments, systematic experimental comparisons and attacks that measure detector performance under attack.
- E4: its task was the detection of fake news, misinformation, disinformation or rumors in news or social media content, or automated fact-checking (claim verification) on fact-checking benchmarks.

Surveys, position papers and system descriptions without a quantitative evaluation were excluded. Studies of fake reviews, fake accounts and bots, face forgery without a news-veracity task, stance detection without veracity labels, Wikipedia hoax articles, and claims taken from question-answering or LLM-response factuality datasets or verified only against tables were also excluded. These clarifications of E4 were made during screening and applied to both searches. Studies from the focused search also had to use an LLM agent, a multi-agent system or a small language model (SLM, E5). For E5, small encoders counted as SLMs when the study called them so, while the synthesis uses the narrower definition of Section 2.5.

## Definitions (Section 2.5)
We group the seven paradigms of this review into four families: traditional ML, deep learning, transformers and LLMs. RAG, LLM agents, multi-agent systems and SLMs are treated as parts of the LLM family, because the underlying model is still a language model and what changes is the system built around it. RAG retrieves documents and gives them to the LLM together with the claim [@Lewis2020RAG]. An LLM agent plans, calls tools such as web search, reads the results and decides the next step [@Yao2023ReAct]. A multi-agent system lets several LLM agents work on the same claim, for example by debating it [@Du2024].

In this review, an SLM is an open-weight generative model with up to about 14 billion parameters. Models of this size can usually be self-hosted, that is, run on the organization's own hardware, and often on one GPU for inference, depending on precision and memory. Encoder models such as BERT and RoBERTa are classified as transformers, although some studies also call them small language models.

## Paradigm order rule (Section 2.6)
For each included study we extracted the year, venue, paradigm of the proposed method, input modality, task, language, datasets, evaluation split, main metric, best reported result of the proposed method with its dataset, the gain over the strongest baseline, and any reported cost or latency. The headline result was the result the authors highlight in the abstract, or otherwise the best result of the proposed method on the first main dataset. Attack and audit studies were recorded with their own measures. The paradigm was assigned by the defining component of the proposed method, with a fixed order: several LLM agents, one LLM agent, an SLM as detector, an LLM that makes the prediction, a fine-tuned transformer encoder, other neural models, and hand-crafted features with classical classifiers. An LLM that only supplies rationales or features to another detector does not change the class, while several LLM agents define the class even when a trained model makes the final prediction. A study whose detector is not named is classed as not reported, and attack and audit studies are classified by the model the study proposes.

## Clarifications used at screening (supplement S2 and screening guide)
- Claims verified only against tables or knowledge graphs are out of scope (E4).
- Claims taken from question-answering or LLM-response factuality datasets are out of scope (E4).
- SLM: an open generative model of up to about 14B parameters; small encoders count for E5 if the study calls them SLMs.
