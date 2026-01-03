from A.config import LOCAL_LANGS
from Translate.translate import translate_model

def translate(text, src, tgt):
    if src in LOCAL_LANGS and tgt in LOCAL_LANGS:
        return translate_model(text, src, tgt)
