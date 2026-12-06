# Step 05: BM25

k1 で TF を飽和させ、b で文書長を正規化する。d08（連呼）と d09（長文）の順位変化を確認する。

## メモ

<!-- 学んだこと・ハマったことを自分の言葉で書く -->

## 参考文献

1. Robertson, S. E., & Walker, S. (1994). Some Simple Effective Approximations to the 2-Poisson Model for Probabilistic Weighted Retrieval. In *SIGIR '94* (pp. 232–241). https://doi.org/10.1007/978-1-4471-2099-5_24 — TF 飽和（k1）と文書長正規化の導出
2. Robertson, S. E., Walker, S., Jones, S., Hancock-Beaulieu, M. M., & Gatford, M. (1995). Okapi at TREC-3. In *Proceedings of the Third Text REtrieval Conference (TREC-3)*, NIST SP 500-225, 109–126. https://trec.nist.gov/pubs/trec3/papers/city.ps.gz — BM25 が初めて登場した報告
3. Robertson, S., & Zaragoza, H. (2009). The Probabilistic Relevance Framework: BM25 and Beyond. *Foundations and Trends in Information Retrieval*, 3(4), 333–389. https://doi.org/10.1561/1500000019
4. Manning, C. D., Raghavan, P., & Schütze, H. (2008). *Introduction to Information Retrieval*. Cambridge University Press. https://nlp.stanford.edu/IR-book/ — §11.4.3「Okapi BM25: a non-binary model」
5. rank_bm25（Python 実装。結果の突き合わせ用）. https://github.com/dorianbrown/rank_bm25
