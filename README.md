# Notion News Poster

Claude API를 사용하여 뉴스 기사를 자동 생성하고 Notion에 포스팅하는 Python 프로그램입니다.

## 기능

- Claude API를 활용한 AI 뉴스 기사 생성
- 다양한 기사 스타일 지원 (정보 전달형, 분석형, 간략형)
- Notion 데이터베이스에 자동 포스팅
- CLI 인터페이스 제공

## 설치

### 1. 의존성 설치

```bash
pip install -r requirements.txt
```

### 2. 환경 변수 설정

`.env.example` 파일을 `.env`로 복사하고 필요한 값을 입력합니다:

```bash
cp .env.example .env
```

`.env` 파일을 편집하여 API 키를 설정합니다:

```
ANTHROPIC_API_KEY=your_anthropic_api_key
NOTION_TOKEN=your_notion_token
NOTION_DATABASE_ID=your_database_id
```

### 3. API 키 발급 방법

#### Anthropic API 키
1. [Anthropic Console](https://console.anthropic.com/)에 접속
2. API Keys 메뉴에서 새 키 생성
3. 생성된 키를 `ANTHROPIC_API_KEY`에 입력

#### Notion Integration 토큰
1. [Notion Integrations](https://www.notion.so/my-integrations)에 접속
2. "New integration" 클릭
3. 이름 입력 후 생성
4. "Internal Integration Token"을 `NOTION_TOKEN`에 입력

#### Notion 데이터베이스 설정
1. Notion에서 새 데이터베이스 생성
2. 데이터베이스에 다음 속성 추가:
   - `Name` (제목) - 기본 제목 속성
   - `Topic` (텍스트) - 기사 주제
   - `Date` (날짜) - 작성일
3. 데이터베이스 우측 상단 (...) 메뉴 > "Add connections" > 생성한 Integration 연결
4. 데이터베이스 URL에서 ID 추출:
   - URL: `https://www.notion.so/workspace/a8aec43384f447ed84390e8e42c2e089?v=...`
   - ID: `a8aec43384f447ed84390e8e42c2e089`

## 사용법

### 기본 사용법

```bash
python notion_news_poster.py "인공지능 기술 동향"
```

### 기사 스타일 지정

```bash
# 정보 전달형 (기본값)
python notion_news_poster.py "기후 변화 대응" --style informative

# 분석형
python notion_news_poster.py "글로벌 경제 전망" --style analytical

# 간략형
python notion_news_poster.py "테크 뉴스" --style brief
```

### 기사 생성만 (Notion 포스팅 없이)

```bash
python notion_news_poster.py "주제" --generate-only
```

## Python 코드에서 사용

```python
from notion_news_poster import NotionNewsPoster, ClaudeNewsGenerator

# 전체 워크플로우 (생성 + 포스팅)
poster = NotionNewsPoster()
result = poster.create_and_post("인공지능 윤리", style="analytical")
print(f"포스팅 완료: {result['url']}")

# 기사 생성만
generator = ClaudeNewsGenerator()
news = generator.generate_news("양자 컴퓨팅")
print(f"제목: {news['title']}")
print(f"본문: {news['body']}")
```

## 프로젝트 구조

```
Claude_test/
├── notion_news_poster.py  # 메인 프로그램
├── requirements.txt       # 의존성 패키지
├── .env.example          # 환경 변수 템플릿
├── .env                  # 환경 변수 (직접 생성)
├── README.md             # 사용 설명서
└── CLAUDE.md             # AI 어시스턴트 가이드라인
```

## 기사 스타일

| 스타일 | 설명 |
|--------|------|
| `informative` | 정보 전달 중심의 객관적인 스타일 (기본값) |
| `analytical` | 심층 분석을 포함한 전문적인 스타일 |
| `brief` | 간결하고 핵심만 담은 스타일 |

## 문제 해결

### "ANTHROPIC_API_KEY 환경 변수가 설정되지 않았습니다"
- `.env` 파일이 존재하는지 확인
- API 키가 올바르게 입력되었는지 확인

### "NOTION_TOKEN 환경 변수가 설정되지 않았습니다"
- Notion Integration 토큰이 올바른지 확인
- Integration이 활성화되어 있는지 확인

### "NOTION_DATABASE_ID 환경 변수가 설정되지 않았습니다"
- 데이터베이스 ID가 올바른지 확인 (32자 영숫자)

### Notion API 오류
- 데이터베이스에 Integration이 연결되어 있는지 확인
- 데이터베이스 속성(Name, Topic, Date)이 올바르게 설정되어 있는지 확인

## 라이선스

MIT License
