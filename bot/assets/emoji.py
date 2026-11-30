class Emoji:
    def __init__(self, emoji_id: str, emoji: str):
        self.emoji_id = emoji_id
        self.html = f"<tg-emoji emoji-id=\"{emoji_id}\">{emoji}</tg-emoji>"


HELLO = Emoji(emoji_id="5985478698722136468", emoji="👋")
CARD = Emoji(emoji_id="5927169041595634481", emoji="💳")
REFRESH = Emoji(emoji_id="5877410604225924969", emoji="🔄")
PROFILE = Emoji(emoji_id="5904630315946611415", emoji="👤")
LANGUAGE = Emoji(emoji_id="5879585266426973039", emoji="🌐")
INFO = Emoji(emoji_id="6028435952299413210", emoji="ℹ️")
SUPPORT = Emoji(emoji_id="6037421444789440735", emoji="💬")
LIGHTNING = Emoji(emoji_id="5881806211195605908", emoji="📸")
BACK = Emoji(emoji_id="6039539366177541657", emoji="⬅️")
TIME = Emoji(emoji_id="5891211339170326418", emoji="⌛️")
GIFT = Emoji(emoji_id="6032644646587338669", emoji="🎁")