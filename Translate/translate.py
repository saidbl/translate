import torch
import re
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from peft import PeftModel
from A.config import MODEL_NAME, LORA_PATH, MAX_LEN

device = "cuda" if torch.cuda.is_available() else "cpu"
use_fp16 = device == "cuda"

# --------- CARGA TOKENIZER ---------
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

# --------- CARGA MODELO BASE ---------
model = AutoModelForSeq2SeqLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float16 if use_fp16 else torch.float32,
)

# --------- CARGA LoRA ---------
model = PeftModel.from_pretrained(model, LORA_PATH)
model = model.to(device)
model.eval()

print(f" Local model loaded on {device} | fp16={use_fp16}")

def translate_once(text, src, tgt):
    tokenizer.src_lang = src
    inputs = tokenizer(text, return_tensors="pt").to(device)
    forced_id = tokenizer.convert_tokens_to_ids(tgt)

    with torch.no_grad():
        out = model.generate(
            **inputs,
            forced_bos_token_id=forced_id,
            max_length=MAX_LEN,
            num_beams=4,
        )
    return tokenizer.decode(out[0], skip_special_tokens=True)


def translate_model(text, src, tgt):
    if src == tgt:
        return text
    # Hindi SIEMPRE pivota por inglés
    if src == "hin_Deva":
        eng = translate_once(text, "hin_Deva", "eng_Latn")
        if tgt == "eng_Latn":
            return eng
        return translate_once(eng, "eng_Latn", tgt)
    # Otros pares directos
    return translate_once(text, src, tgt)




