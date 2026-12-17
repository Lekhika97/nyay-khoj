"""Paths, constants and language tables shared by every module."""
import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")

DATA = Path(os.getenv("NYAY_DATA_DIR", ROOT / "data"))          # overridable for tests
RAW = DATA / "raw"
PROCESSED = DATA / "processed"
INDEX = DATA / "index"
EVAL_DIR = ROOT / "evaluation"            # test queries, outputs and results (code: src/evaluation/)
EVAL_RESULTS = Path(os.getenv("NYAY_EVAL_RESULTS", EVAL_DIR / "results"))
for _p in (RAW, PROCESSED, INDEX, EVAL_RESULTS):
    _p.mkdir(parents=True, exist_ok=True)

# Param 2 Embedding (the only AI model used anywhere in this project)
API_URL = os.getenv("PARAM_API_URL", "https://api-3cf4b59f.bharatgen.com/v1/embeddings")
MODEL = "param2-embedding"
CREDITS_PER_1K_TOKENS = 0.10
BUDGET_CAP = float(os.getenv("BUDGET_CAP", "95"))   # hard stop, credits
BATCH_SIZE = 32
TARGET_TOKENS = int(os.getenv("TARGET_TOKENS", "256"))  # summary length per judgment

# Supreme Court open data (AWS Open Data, CC-BY-4.0, Dattam Labs)
BUCKET = "https://indian-supreme-court-judgments.s3.amazonaws.com"

# Filename language code -> ISO-ish code used in the app
FILE_LANG = {
    "EN": "en", "HIN": "hi", "TAM": "ta", "TEL": "te", "MAR": "mr", "GUJ": "gu", "MAL": "ml",
    "PUN": "pa", "BEN": "bn", "ORI": "or", "KAN": "kn", "URD": "ur", "NEP": "ne", "ASM": "as",
    "KOK": "kok", "SAN": "sat",          # SAN = Santali (Ol Chiki), not Sanskrit
}
LANG_NAME = {
    "en": "English", "hi": "Hindi", "ta": "Tamil", "te": "Telugu", "mr": "Marathi", "gu": "Gujarati",
    "ml": "Malayalam", "pa": "Punjabi", "bn": "Bengali", "or": "Odia", "kn": "Kannada", "ur": "Urdu",
    "ne": "Nepali", "as": "Assamese", "kok": "Konkani", "sat": "Santali",
}
LANG_NATIVE = {
    "en": "English", "hi": "हिन्दी", "ta": "தமிழ்", "te": "తెలుగు", "mr": "मराठी", "gu": "ગુજરાતી",
    "ml": "മലയാളം", "pa": "ਪੰਜਾਬੀ", "bn": "বাংলা", "or": "ଓଡ଼ିଆ", "kn": "ಕನ್ನಡ", "ur": "اردو",
    "ne": "नेपाली", "as": "অসমীয়া", "kok": "कोंकणी", "sat": "ᱥᱟᱱᱛᱟᱲᱤ",
}
# Unicode block each language should mostly be written in (used to reject garbled extraction)
SCRIPT_RANGE = {
    "hi": (0x0900, 0x097F), "mr": (0x0900, 0x097F), "ne": (0x0900, 0x097F), "sat": (0x1C50, 0x1C7F),
    "kok": (0x0900, 0x097F), "bn": (0x0980, 0x09FF), "as": (0x0980, 0x09FF), "pa": (0x0A00, 0x0A7F),
    "gu": (0x0A80, 0x0AFF), "or": (0x0B00, 0x0B7F), "ta": (0x0B80, 0x0BFF), "te": (0x0C00, 0x0C7F),
    "kn": (0x0C80, 0x0CFF), "ml": (0x0D00, 0x0D7F), "ur": (0x0600, 0x06FF),
}
# Starting guesses for characters per token; overwritten by `python -m src.calibrate`
DEFAULT_CHARS_PER_TOKEN = {
    "en": 4.2, "hi": 3.4, "mr": 3.2, "ne": 3.2, "gu": 3.2, "pa": 3.2, "bn": 3.0, "as": 3.0,
    "or": 3.0, "ta": 2.8, "te": 2.8, "kn": 2.8, "ml": 2.6, "ur": 3.4,
}

# Search tuning (src/evaluation/eval_topic.py writes label-calibrated values to data/index/thresholds.json)
SECTION_BOOST = 0.03
TOPIC_BOOST = float(os.getenv("TOPIC_BOOST", "0.08"))   # lift for judgments that mention the query's topic words (src/terms.py)
STRONG_MIN_MARGIN = 0.05   # 'Strong' also needs the score this far above the query's median document score
# Match-strength labels. Calibrated on realistic short queries vs ~256-token summaries (top-1 scores
# 0.52-0.83, unrelated documents ~0.42-0.58). A result is also upgraded when it stands out from the
# query's typical (median) document score. `python -m src.evaluation.eval_topic` refines these from human labels.
DEFAULT_WEAK, DEFAULT_GOOD = 0.62, 0.72          # absolute cosine: >= weak -> Good, >= good -> Strong
MARGIN_GOOD, MARGIN_STRONG = 0.12, 0.25          # score minus the query's median document score
