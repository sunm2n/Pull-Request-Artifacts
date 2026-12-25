# 링크드인 피드 추천 아키텍처

PR 아티팩트로 아키텍처를 설명하는 예시입니다. 그림은 같은 폴더의
[`linkedin-feed-architecture.html`](linkedin-feed-architecture.html)에 있고, 이 PR의 Artifacts 탭에도 올라가 있습니다.

## 요약

링크드인이 공개한 자료 기준으로 피드 추천은 세 부분으로 나뉩니다.

| 부분 | 하는 일 | 핵심 구성 |
| --- | --- | --- |
| 미리 계산 (니어라인) | 글과 회원을 텍스트 프롬프트로 만들고 임베딩을 계산해 저장 | LLaMA-3 3B 듀얼 인코더(가중치 공유), 3072차원. 글은 GPU 인덱스, 회원은 키값 저장소 |
| 검색 | 회원 벡터와 가까운 글을 후보로 추림 | GPU 코사인 kNN(GPU-RAR), 50ms 미만, 후보 1,000~2,000개 |
| 랭킹 | 회원 이력을 순서대로 읽고 후보를 한 번에 채점 | Feed SR(디코더 전용 트랜스포머), 이력 1,000건, 요청당 후보 약 512개 |

랭킹 뒤에는 행동별 확률을 가중 합으로 묶고 비즈니스 로직을 적용해 피드를 만듭니다.

## 확실하지 않은 것

- 검색 논문 안에서 후보 개수가 다릅니다(초록 2,000개, 본문 1,000개).
- 엔지니어링 글은 랭커를 Generative Recommender, 논문은 Feed SR이라고 부릅니다.
- 운영 모델의 층 수와 차원, 전체 지연 시간, 최종 점수의 가중치는 공개되지 않았습니다.
- LLM 검색이 기존 검색 소스 가운데 어느 것을 실제로 대체했는지는 자료에 없습니다.

## 출처

1. [Engineering the next generation of LinkedIn's Feed](https://www.linkedin.com/blog/engineering/feed/engineering-the-next-generation-of-linkedins-feed), Hristo Danchev, LinkedIn Engineering, 2026-03-12
2. [An Industrial-Scale Sequential Recommender for LinkedIn Feed Ranking](https://arxiv.org/abs/2602.12354), arXiv 2602.12354
3. [Large Scale Retrieval for the LinkedIn Feed using Causal Language Models](https://arxiv.org/abs/2510.14223), arXiv 2510.14223
