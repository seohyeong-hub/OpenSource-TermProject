import argparse
import re
from collections import Counter
from transformers import pipeline


STOPWORDS = {
    "그리고", "하지만", "그러나", "또한", "또는", "및", "등", "수", "것", "이", "그", "저",
    "에서", "으로", "로", "에게", "의", "가", "을", "를", "은", "는", "도", "만", "과", "와",
    "있다", "없다", "하다", "되다", "이다", "한다", "된다", "있는", "없는", "하는", "되는",
    "the", "and", "for", "with", "that", "this", "from", "are", "was", "were", "have", "has",
    "but", "not", "you", "your", "can", "will", "into", "about", "more", "than", "also"
}


def extract_keywords(text: str, top_k: int = 5) -> list[tuple[str, int]]:
    tokens = re.findall(r"[가-힣A-Za-z0-9_]{2,}", text.lower())
    filtered = [t for t in tokens if t not in STOPWORDS and not t.isdigit()]
    return Counter(filtered).most_common(top_k)


def summarize_text(text: str, model_name: str, max_length: int, min_length: int) -> str:
    summarizer = pipeline("summarization", model=model_name)
    result = summarizer(
        text,
        max_length=max_length,
        min_length=min_length,
        do_sample=False,
    )
    return result[0]["summary_text"]


def main() -> None:
    parser = argparse.ArgumentParser(description="HuggingFace 텍스트 요약 및 키워드 추출기")
    parser.add_argument("--text", type=str, help="요약할 원문 텍스트")
    parser.add_argument("--file", type=str, help="요약할 원문이 담긴 .txt 파일 경로")
    parser.add_argument(
        "--model",
        type=str,
        default="sshleifer/distilbart-cnn-12-6",
        help="HuggingFace 요약 모델명 (기본값: sshleifer/distilbart-cnn-12-6)",
    )
    parser.add_argument("--max-len", type=int, default=120, help="최대 요약 길이")
    parser.add_argument("--min-len", type=int, default=30, help="최소 요약 길이")
    parser.add_argument("--top-k", type=int, default=5, help="추출할 키워드 개수")
    args = parser.parse_args()

    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            source_text = f.read().strip()
    elif args.text:
        source_text = args.text.strip()
    else:
        source_text = (
            "Open-source software allows developers to inspect, modify, and distribute source code. "
            "Libraries such as Hugging Face Transformers make it straightforward to run pretrained "
            "natural language processing models locally or in research prototypes."
        )

    summary = summarize_text(source_text, args.model, args.max_len, args.min_len)
    keywords = extract_keywords(source_text, args.top_k)

    print("=== 요약 결과 ===")
    print(summary)
    print("\n=== 주요 키워드 ===")
    for word, count in keywords:
        print(f"- {word}: {count}회")


if __name__ == "__main__":
    main()
