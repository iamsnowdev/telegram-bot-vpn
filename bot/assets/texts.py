from pathlib import Path
from pydantic import BaseModel, ConfigDict
import yaml


yaml_path = Path(__file__).parent / "texts.yml"


with open(yaml_path, "r", encoding="utf-8") as file:
    data = yaml.safe_load(file)


class FrozenModel(BaseModel):
    model_config = ConfigDict(frozen=True)


# Message texts
class Texts(FrozenModel):
    start: str


# Keyboard texts
class StartKeyboard(FrozenModel):
    buy: str
    refresh: str
    profile: str
    language: str
    info: str
    support: str
    connect: str


class KeyboardsTexts(FrozenModel):
    start: StartKeyboard


class LanguageTexts(FrozenModel):
    texts: Texts
    keyboards_texts: KeyboardsTexts


# All texts
class AllTexts(FrozenModel):
    en: LanguageTexts
    ru: LanguageTexts

    def get(self, lang: str) -> LanguageTexts:
        return getattr(self, lang, self.en)


all_texts = AllTexts.model_validate(data)


def get_texts(lang: str) -> Texts:
    return all_texts.get(lang=lang).texts


def keyboard_texts(lang: str) -> KeyboardsTexts:
    return all_texts.get(lang=lang).keyboards_texts