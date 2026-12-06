# sparse-vector-reinvent

Implement successive generations of sparse vector search, from Boolean retrieval through BM25.

## Roadmap

| Step | Method | What you will learn |
|------|------|----------|
| 01 | Boolean retrieval | Inverted indexes; AND / OR / NOT |
| 02 | Bag-of-Words | Binary sparse vectors; dot product as the number of shared terms |
| 03 | TF | Term-count vectors; dot product and cosine similarity |
| 04 | TF-IDF | Giving rare terms more weight (IDF); the vector space model |
| 05 | BM25 | TF saturation (`k1`); document-length normalization (`b`) |

## Use Colab from VS Code

1. Open this folder in VS Code. Enable the recommended **Python**, **Jupyter**, and **Colab** extensions (already installed in this environment).
2. Open `steps/01_boolean/learn.ipynb` in the **notebook editor**. Click **Select Kernel** in the upper-right corner, then choose **Colab** → **Auto Connect** from the kernel picker. Auto Connect does not appear in the "Colab" command list opened with `⌘⇧P`.
3. Sign in to your Google account if prompted, then run the cells in order.

Each notebook includes a copy of the corpus from `data/corpus.py`, so it runs on a remote Colab runtime without transferring additional files. If you change the corpus, update the first code cell in each notebook as well.

## References

General reference: Manning, C. D., Raghavan, P., & Schütze, H. (2008). *Introduction to Information Retrieval*. Cambridge University Press. https://nlp.stanford.edu/IR-book/

### Step 01 Boolean retrieval

- Zobel, J., & Moffat, A. (2006). Inverted files for text search engines. *ACM Computing Surveys*, 38(2), 6. https://doi.org/10.1145/1132956.1132959

### Step 02 Bag-of-Words

- Harris, Z. S. (1954). Distributional Structure. *Word*, 10(2-3), 146–162. https://doi.org/10.1080/00437956.1954.11659520 — An early use of the phrase "bag of words."
- scikit-learn: The Bag of Words representation (`CountVectorizer`, `binary=True`). https://scikit-learn.org/stable/modules/feature_extraction.html#the-bag-of-words-representation

### Step 03 TF

- Luhn, H. P. (1957). A Statistical Approach to Mechanized Encoding and Searching of Literary Information. *IBM Journal of Research and Development*, 1(4), 309–317. https://doi.org/10.1147/rd.14.0309 — An early proposal to measure importance using term frequency.
- Salton, G., Wong, A., & Yang, C. S. (1975). A vector space model for automatic indexing. *Communications of the ACM*, 18(11), 613–620. https://doi.org/10.1145/361219.361220

### Step 04 TF-IDF

- Spärck Jones, K. (1972). A statistical interpretation of term specificity and its application in retrieval. *Journal of Documentation*, 28(1), 11–21. https://doi.org/10.1108/eb026526 — The original IDF paper.
- Salton, G., & Buckley, C. (1988). Term-weighting approaches in automatic text retrieval. *Information Processing & Management*, 24(5), 513–523. https://doi.org/10.1016/0306-4573(88)90021-0
- scikit-learn: Tf–idf term weighting (the same smoothed IDF formula used in this notebook). https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting

### Step 05 BM25

- Robertson, S. E., & Walker, S. (1994). Some Simple Effective Approximations to the 2-Poisson Model for Probabilistic Weighted Retrieval. In *SIGIR '94* (pp. 232–241). https://doi.org/10.1007/978-1-4471-2099-5_24 — Derives TF saturation (`k1`) and document-length normalization.
- Robertson, S. E., Walker, S., Jones, S., Hancock-Beaulieu, M. M., & Gatford, M. (1995). Okapi at TREC-3. In *Proceedings of the Third Text REtrieval Conference (TREC-3)*, NIST SP 500-225, 109–126. https://trec.nist.gov/pubs/trec3/papers/city.ps.gz — The first report introducing BM25.
- Robertson, S., & Zaragoza, H. (2009). The Probabilistic Relevance Framework: BM25 and Beyond. *Foundations and Trends in Information Retrieval*, 3(4), 333–389. https://doi.org/10.1561/1500000019
- rank_bm25 (Python implementation for checking results). https://github.com/dorianbrown/rank_bm25
