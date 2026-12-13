# ✨ SummaryLens — 텍스트 요약 & 키워드 추출 CLI

> Author: 서형 · OpenSource Term Project

긴 글을 읽는 데 드는 시간을 줄이기 위해 만든 Python 기반 텍스트 요약 및 핵심 키워드 추출 도구입니다. Hugging Face `transformers` 파이프라인을 활용해 문맥을 요약하고, 본문 내 반복 단어를 집계해 주요 키워드를 함께 보여줍니다.

---

## 무엇을 할 수 있나요?

- **문단/문장 요약:** `transformers`의 요약 파이프라인(`sshleifer/distilbart-cnn-12-6`)을 이용해 원문의 핵심 내용을 짧게 정리합니다.
- **키워드 빈도 추출:** 불용어를 걸러낸 뒤 자주 등장하는 핵심 단어를 횟수와 함께 출력합니다.
- **다양한 입력 방식 지원:** 직접 문자열을 넘기거나 `.txt` 파일을 불러와 한 번에 처리할 수 있습니다.

---

## 빠른 시작

### 1. 환경 준비
Python 3.9 이상 환경에서 아래 명령어로 필요한 패키지를 설치합니다.

```bash
pip install -r requirements.txt
```

---
## 참고 문헌
Hugging Face Transformers Documentation: https://huggingface.co/docs/transformers/index
Hugging Face Summarization Pipeline API: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.SummarizationPipeline
