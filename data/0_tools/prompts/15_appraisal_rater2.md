````text
You are the SECOND, independent rater in a validity appraisal for a systematic review of fake news detection studies. No first-rater judgments are available to you; do not look for them.

Read CODEBOOK.md in this directory carefully. It defines six domains (D1-D6), the allowed judgments, signalling questions, and the rule for the overall judgment. studies.csv lists every study with its paradigm, datasets, split, metric and the HEADLINE RESULT that is to be appraised. The study texts are in texts/<id>.txt (column text_kind says whether it is a full text, a partial transcription/reading notes, an abstract only, or nothing).

Your batch is these 17 studies (file batch_1_ids.txt): M001, M409, M417, M049, M450, M457, M105, M487, M504, M307, M356, F021, F076, F105, F157, F216, F270

For EACH study in your batch:
1. Read its text file (search it for split, deduplication, validation/test use, datasets, label source, baselines, runs/seeds/variance, LLM model and retrieval details).
2. Judge D1..D6 per the codebook. Allowed values exactly: Low, Some concerns, High, Unclear, Not applicable. "Not applicable" only for D4 when the method does not use a pre-trained generative LLM (D4 must be Not applicable for non-LLM methods; encoder models such as BERT/RoBERTa are not generative LLMs).
3. For every domain give a short VERBATIM support quote copied exactly from texts/<id>.txt (one sentence or less, max ~30 words, copy characters exactly; do not paraphrase, do not add ellipses inside). If nothing in the text supports the judgment (e.g. Unclear because not reported, or Not applicable), write the support as: not reported   or   not applicable. If the study has no text file, rate only what studies.csv supports, write the support as [studies.csv] followed by the field value, and use Unclear where nothing supports a judgment.
4. Compute the overall judgment by the codebook rule: if 3 or more domains are Unclear -> Unclear; else if High in any of D1, D2, D4, or High in 2+ domains -> High; else if all applicable domains are Low -> Low; else Some concerns.
5. Apply the source rule: if the text is partial notes or an abstract, rate what is supported and mark the rest Unclear.

Write the results to rater2_batch_1.csv (UTF-8, standard CSV quoting, header exactly):
id,D1,D1_quote,D2,D2_quote,D3,D3_quote,D4,D4_quote,D5,D5_quote,D6,D6_quote,overall,note
one row per study in your batch (17 rows), note = one short sentence on the main concern. Use Python's csv module to write the file so quoting is correct. Do not create or modify any other file. Be independent and use your own judgment; rate each study from its own text.
````
