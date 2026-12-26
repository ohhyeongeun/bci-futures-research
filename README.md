# BCI와 전뇌 에뮬레이션 연구

공개 연구 초고 v0.3 (2026-12-26). 동료심사를 거치지 않았습니다.

| 언어 | PDF | 편집용 원고 |
|---|---|---|
| 한국어 (기준본) | [PDF](BCI_research_ko.pdf) | [Markdown](BCI_research_ko.md) · [LaTeX](BCI_research_ko.tex) |
| English | [PDF](BCI_research_en.pdf) | [Markdown](BCI_research_en.md) · [LaTeX](BCI_research_en.tex) |
| 中文 | [PDF](BCI_research_zh.pdf) | [Markdown](BCI_research_zh.md) · [LaTeX](BCI_research_zh.tex) |

- [검증 설명](VERIFICATION_ko.md) · [검증 자료 ZIP](BCI_verification.zip)
- `python3 verify.py`: 비용·인력·데이터 규모의 산술 검산. 임상 효능이나 기술 실현을 검증한 것이 아닙니다.
- 다시 만들기: `pandoc -s --wrap=none BCI_research_ko.md -o BCI_research_ko.tex --pdf-engine=xelatex` 뒤 `xelatex BCI_research_ko.tex` 두 번 (Noto Serif CJK 글꼴 필요).

저자: 오현근, 청주대학교 인문사회대학 지적학과 ([ORCID 0009-0007-6327-2520](https://orcid.org/0009-0007-6327-2520)). 이해관계와 연구비 지원이 없습니다. AI 도구 사용 내역은 원고 끝에 있습니다.

영어·중국어판은 번역본이며 원어민이나 전공자의 검토를 받지 않았습니다. 내용이 다르면 한국어판을 따릅니다. 의학적 조언이나 투자 조언이 아닙니다.

## 라이선스

글, 표, 입력 자료는 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), 검산 코드(`verify.py`)는 MIT입니다. 자세한 내용은 [LICENSE](LICENSE)에 있습니다.
