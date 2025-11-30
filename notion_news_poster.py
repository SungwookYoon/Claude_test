"""
Notion News Poster - Claude API로 뉴스 기사를 생성하고 Notion에 포스팅하는 프로그램
"""

import os
import anthropic
from notion_client import Client
from datetime import datetime
from dotenv import load_dotenv

# 환경 변수 로드
load_dotenv()


class ClaudeNewsGenerator:
    """Claude API를 사용하여 뉴스 기사를 생성하는 클래스"""

    def __init__(self):
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY 환경 변수가 설정되지 않았습니다.")
        self.client = anthropic.Anthropic(api_key=api_key)

    def generate_news(self, topic: str, style: str = "informative") -> dict:
        """
        주어진 주제에 대한 뉴스 기사를 생성합니다.

        Args:
            topic: 뉴스 기사의 주제
            style: 기사 스타일 (informative, analytical, brief)

        Returns:
            dict: 제목과 본문이 포함된 딕셔너리
        """
        style_prompts = {
            "informative": "정보 전달 중심의 객관적인 스타일로",
            "analytical": "심층 분석을 포함한 전문적인 스타일로",
            "brief": "간결하고 핵심만 담은 스타일로"
        }

        style_instruction = style_prompts.get(style, style_prompts["informative"])

        prompt = f"""다음 주제에 대한 뉴스 기사를 {style_instruction} 작성해주세요.

주제: {topic}

다음 형식으로 작성해주세요:
1. 제목: 눈길을 끄는 뉴스 제목 (한 줄)
2. 본문: 3-5 문단의 뉴스 기사

응답 형식:
제목: [제목 내용]
---
[본문 내용]
"""

        message = self.client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=2000,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        response_text = message.content[0].text

        # 제목과 본문 분리
        parts = response_text.split("---", 1)
        if len(parts) == 2:
            title_part = parts[0].strip()
            body = parts[1].strip()

            # "제목:" 접두사 제거
            if title_part.startswith("제목:"):
                title = title_part[3:].strip()
            else:
                title = title_part
        else:
            # 구분자가 없는 경우 첫 줄을 제목으로 사용
            lines = response_text.strip().split("\n", 1)
            title = lines[0].replace("제목:", "").strip()
            body = lines[1].strip() if len(lines) > 1 else ""

        return {
            "title": title,
            "body": body,
            "topic": topic,
            "generated_at": datetime.now().isoformat()
        }


class NotionPoster:
    """Notion API를 사용하여 페이지를 생성하는 클래스"""

    def __init__(self):
        token = os.getenv("NOTION_TOKEN")
        if not token:
            raise ValueError("NOTION_TOKEN 환경 변수가 설정되지 않았습니다.")
        self.client = Client(auth=token)
        self.database_id = os.getenv("NOTION_DATABASE_ID")

    def create_page(self, title: str, body: str, topic: str = None) -> str:
        """
        Notion에 새 페이지를 생성합니다.

        Args:
            title: 페이지 제목
            body: 페이지 본문
            topic: 기사 주제 (선택)

        Returns:
            str: 생성된 페이지 URL
        """
        if not self.database_id:
            raise ValueError("NOTION_DATABASE_ID 환경 변수가 설정되지 않았습니다.")

        # 본문을 Notion 블록으로 변환
        blocks = self._text_to_blocks(body)

        # 페이지 속성 설정
        properties = {
            "Name": {
                "title": [
                    {
                        "text": {
                            "content": title
                        }
                    }
                ]
            }
        }

        # 주제 태그 추가 (데이터베이스에 Topic 속성이 있는 경우)
        if topic:
            properties["Topic"] = {
                "rich_text": [
                    {
                        "text": {
                            "content": topic
                        }
                    }
                ]
            }

        # 날짜 속성 추가
        properties["Date"] = {
            "date": {
                "start": datetime.now().strftime("%Y-%m-%d")
            }
        }

        # 페이지 생성
        page = self.client.pages.create(
            parent={"database_id": self.database_id},
            properties=properties,
            children=blocks
        )

        return page["url"]

    def _text_to_blocks(self, text: str) -> list:
        """
        텍스트를 Notion 블록 형식으로 변환합니다.
        """
        blocks = []
        paragraphs = text.split("\n\n")

        for para in paragraphs:
            para = para.strip()
            if not para:
                continue

            # 제목 처리 (##, ### 등)
            if para.startswith("### "):
                blocks.append({
                    "object": "block",
                    "type": "heading_3",
                    "heading_3": {
                        "rich_text": [{"type": "text", "text": {"content": para[4:]}}]
                    }
                })
            elif para.startswith("## "):
                blocks.append({
                    "object": "block",
                    "type": "heading_2",
                    "heading_2": {
                        "rich_text": [{"type": "text", "text": {"content": para[3:]}}]
                    }
                })
            elif para.startswith("# "):
                blocks.append({
                    "object": "block",
                    "type": "heading_1",
                    "heading_1": {
                        "rich_text": [{"type": "text", "text": {"content": para[2:]}}]
                    }
                })
            else:
                # 일반 문단
                # Notion API는 2000자 제한이 있으므로 분할
                chunks = [para[i:i+2000] for i in range(0, len(para), 2000)]
                for chunk in chunks:
                    blocks.append({
                        "object": "block",
                        "type": "paragraph",
                        "paragraph": {
                            "rich_text": [{"type": "text", "text": {"content": chunk}}]
                        }
                    })

        return blocks


class NotionNewsPoster:
    """뉴스 생성과 Notion 포스팅을 통합하는 메인 클래스"""

    def __init__(self):
        self.generator = ClaudeNewsGenerator()
        self.poster = NotionPoster()

    def create_and_post(self, topic: str, style: str = "informative") -> dict:
        """
        뉴스 기사를 생성하고 Notion에 포스팅합니다.

        Args:
            topic: 뉴스 주제
            style: 기사 스타일

        Returns:
            dict: 결과 정보
        """
        print(f"뉴스 기사 생성 중: {topic}")
        news = self.generator.generate_news(topic, style)

        print(f"Notion에 포스팅 중: {news['title']}")
        url = self.poster.create_page(
            title=news["title"],
            body=news["body"],
            topic=topic
        )

        print(f"포스팅 완료: {url}")

        return {
            "title": news["title"],
            "url": url,
            "generated_at": news["generated_at"]
        }


def main():
    """메인 함수 - CLI 인터페이스"""
    import argparse

    parser = argparse.ArgumentParser(
        description="Claude API로 뉴스 기사를 생성하고 Notion에 포스팅합니다."
    )
    parser.add_argument(
        "topic",
        help="뉴스 기사 주제"
    )
    parser.add_argument(
        "--style",
        choices=["informative", "analytical", "brief"],
        default="informative",
        help="기사 스타일 (기본값: informative)"
    )
    parser.add_argument(
        "--generate-only",
        action="store_true",
        help="기사 생성만 하고 Notion에 포스팅하지 않음"
    )

    args = parser.parse_args()

    try:
        if args.generate_only:
            # 기사 생성만
            generator = ClaudeNewsGenerator()
            news = generator.generate_news(args.topic, args.style)
            print("\n" + "="*50)
            print(f"제목: {news['title']}")
            print("="*50)
            print(news['body'])
            print("="*50)
        else:
            # 기사 생성 및 포스팅
            poster = NotionNewsPoster()
            result = poster.create_and_post(args.topic, args.style)
            print(f"\n성공적으로 포스팅되었습니다!")
            print(f"제목: {result['title']}")
            print(f"URL: {result['url']}")

    except ValueError as e:
        print(f"설정 오류: {e}")
        print("\n환경 변수를 확인해주세요:")
        print("- ANTHROPIC_API_KEY: Claude API 키")
        print("- NOTION_TOKEN: Notion Integration 토큰")
        print("- NOTION_DATABASE_ID: Notion 데이터베이스 ID")
        return 1
    except Exception as e:
        print(f"오류 발생: {e}")
        return 1

    return 0


if __name__ == "__main__":
    exit(main())
