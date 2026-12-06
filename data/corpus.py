"""全ステップ共通のコーパスとクエリ。

各文書には「どのステップで差が見えるか」を狙った仕掛けを入れてある。

- "the" / "a" のようにほぼ全文書に出る語    → Step 04 (IDF) で軽くなる
- "siamese" / "thailand" のような珍しい語    → Step 04 (IDF) で重くなる
- d08: "cat" を連呼するキーワード詰め込み    → Step 02 (BoW) では 1 回扱い、Step 03/04 では過大評価、Step 05 (k1) で飽和
- d09: "cat" が 1 回だけ出る長い文書         → Step 05 (b) の文書長正規化
- "Cats" と "cat"、"dogs" と "dog"           → 単純なトークナイズでは別の語扱いになる（限界を体感する）

トークナイズ（小文字化、記号除去、分割）は各ステップで自分で書く。
ここには生のテキストだけを置く。
"""

DOCS: dict[str, str] = {
    "d01": "The cat sat on the mat.",
    "d02": "The dog sat on the log.",
    "d03": "Cats and dogs are popular pets.",
    "d04": "My cat chased a mouse in the garden.",
    "d05": "The dog chased the cat up the tree.",
    "d06": "A Siamese cat is a cat breed from Thailand.",
    "d07": "Python is a popular programming language for building search engines.",
    # キーワード詰め込み（スパム的な文書）
    "d08": "cat cat cat cat cat cat cat cat buy cheap cat toys cat cat cat",
    # 長い文書。"cat" は 1 回だけ
    "d09": (
        "Taking care of a pet is a long term commitment. "
        "A dog needs regular exercise, a balanced diet, and visits to the vet. "
        "Training a dog takes patience, and every dog learns at its own pace. "
        "Owners should also think about grooming, insurance, and what happens "
        "when they travel. Some families choose a cat instead because it is "
        "more independent, but every pet deserves time and attention."
    ),
    "d10": "The quick brown fox jumps over the lazy dog.",
    "d11": "Feeding your cat: how much food does a cat need each day?",
    "d12": "Dogs need daily walks, but cats do not.",
}

# Step 01 用: Boolean クエリ（演算子は大文字）
BOOLEAN_QUERIES: list[str] = [
    "cat",
    "cat AND dog",
    "cat OR mouse",
    "cat NOT dog",
    "dog AND chased",
    "(cat OR dog) AND sat",
]

# Step 02〜05 用: 自由文クエリ（順位付き検索）
QUERIES: list[str] = [
    "cat",               # d08（連呼）と d09（長文）の扱いが世代ごとに変わる
    "siamese cat",       # 珍しい語 "siamese" が効くか（IDF）
    "the cat",           # "the" がノイズになるか（IDF）
    "cat food",          # 2 語とも含む d11 が上に来るか
    "dog chased cat",    # 複数語の一致度
    "popular pets",      # d03 と d07（"popular" だけ一致）の差
]


if __name__ == "__main__":
    # コーパスの概要を表示: python data/corpus.py
    for doc_id, text in DOCS.items():
        n_words = len(text.split())
        preview = text if len(text) <= 60 else text[:57] + "..."
        print(f"{doc_id}  ({n_words:>3} words)  {preview}")
    print(f"\n文書数: {len(DOCS)}  Boolean クエリ: {len(BOOLEAN_QUERIES)}  自由文クエリ: {len(QUERIES)}")
