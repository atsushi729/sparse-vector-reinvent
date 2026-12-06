# Step 02: Bag-of-Words

文書を語の集合（0/1 のスパースベクトル）にし、内積＝共通語の数で順位を付ける。語順と出現回数を捨てていることを確認する。

## メモ

<!-- 学んだこと・ハマったことを自分の言葉で書く -->

## 参考文献

1. Harris, Z. S. (1954). Distributional Structure. *Word*, 10(2-3), 146–162. https://doi.org/10.1080/00437956.1954.11659520 — "bag of words" という表現の初期の用例
2. Manning, C. D., Raghavan, P., & Schütze, H. (2008). *Introduction to Information Retrieval*. Cambridge University Press. https://nlp.stanford.edu/IR-book/ — §6.2「Term frequency and weighting」（Bag-of-Words モデル）
3. scikit-learn: The Bag of Words representation（`CountVectorizer`, `binary=True`）. https://scikit-learn.org/stable/modules/feature_extraction.html#the-bag-of-words-representation
