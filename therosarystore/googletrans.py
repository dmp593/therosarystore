from django.utils.translation import get_language
from googletrans import Translator


async def trans(
    text: str,
    source_lang: str | None = None,
    target_lang: str | None = None
) -> str | None:
    async with Translator() as translator:
        text_result = await translator.translate(
            text=text,
            source_lang=source_lang,
            target_lang=target_lang or get_language()
        )

        return text_result.text
