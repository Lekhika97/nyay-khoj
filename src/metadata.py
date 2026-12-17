"""Deterministic (rule-based) metadata: statute sections and acts mentioned, in English and Indian scripts."""
import re

DIGITS = str.maketrans(
    "०१२३४५६७८९০১২৩৪৫৬৭৮৯੦੧੨੩੪੫੬੭੮੯૦૧૨૩૪૫૬૭૮૯୦୧୨୩୪୫୬୭୮୯௦௧௨௩௪௫௬௭௮௯౦౧౨౩౪౫౬౭౮౯೦೧೨೩೪೫೬೭೮೯൦൧൨൩൪൫൬൭൮൯",
    "0123456789" * 9,
)

SECTION_PATTERNS = [
    r"\b(?:Section|Sections|Sec\.?|S\.|s\.|u/s\.?|u/ss\.?)\s*(\d{1,4}[A-Z]?)",
    r"धारा(?:ओं)?\s*(\d{1,4})",           # Hindi / Marathi / Nepali
    r"कलम\s*(\d{1,4})",                   # Marathi
    r"ধারা\s*(\d{1,4})",                  # Bengali
    r"ਧਾਰਾ\s*(\d{1,4})",                  # Punjabi
    r"કલમ\s*(\d{1,4})",                   # Gujarati
    r"பிரிவு\s*(\d{1,4})",                # Tamil
    r"సెక్షన్\s*(\d{1,4})",                # Telugu
    r"ಸೆಕ್ಷನ್\s*(\d{1,4})",                # Kannada
    r"വകുപ്പ്\s*(\d{1,4})",                # Malayalam
    r"ଧାରା\s*(\d{1,4})",                  # Odia
]

ACTS = {
    "Indian Penal Code": [r"\bIPC\b", r"Indian Penal Code", r"Penal Code", r"भारतीय दंड संहिता", r"भा\.?\s?दं\.?\s?सं", r"दंड संहिता"],
    "Code of Criminal Procedure": [r"Cr\.?\s?P\.?\s?C", r"Code of Criminal Procedure", r"दंड प्रक्रिया संहिता"],
    "Code of Civil Procedure": [r"\bCPC\b", r"Code of Civil Procedure", r"सिविल प्रक्रिया संहिता"],
    "Constitution of India": [r"Constitution of India", r"\bArticle\s*\d+", r"संविधान", r"अनुच्छेद"],
    "Negotiable Instruments Act": [r"Negotiable Instruments", r"परक्राम्य लिखत"],
    "Arbitration Act": [r"Arbitration", r"मध्यस्थता", r"माध्यस्थम्"],
    "Land Acquisition": [r"Land Acquisition", r"भूमि अर्जन", r"भूमि अधिग्रहण"],
    "Forest Act": [r"Forest Act", r"वन अधिनियम"],
    "Motor Vehicles Act": [r"Motor Vehicles Act", r"मोटर (?:यान|वाहन) अधिनियम"],
    "Hindu Marriage Act": [r"Hindu Marriage Act", r"हिंदू विवाह अधिनियम"],
    "NDPS Act": [r"\bNDPS\b", r"Narcotic Drugs", r"स्वापक"],
    "Prevention of Corruption Act": [r"Prevention of Corruption", r"भ्रष्टाचार निवारण"],
    "Income Tax Act": [r"Income Tax Act", r"Income-tax Act", r"आयकर अधिनियम"],
    "GST / Excise / Customs": [r"\bGST\b", r"Central Excise", r"Customs Act", r"सीमा शुल्क", r"उत्पाद शुल्क"],
    "Specific Relief Act": [r"Specific Relief", r"विनिर्दिष्ट अनुतोष"],
    "Contract Act": [r"Contract Act", r"संविदा अधिनियम"],
    "Evidence Act": [r"Evidence Act", r"साक्ष्य अधिनियम"],
    "Consumer Protection Act": [r"Consumer Protection", r"उपभोक्ता संरक्षण"],
    "Service law": [r"\bseniority\b", r"\bpromotion\b", r"\bpension\b", r"वरिष्ठता", r"पदोन्नति", r"पेंशन"],
}


def norm_digits(text):
    return (text or "").translate(DIGITS)


def sections(text):
    t = norm_digits(text)
    return sorted({m for p in SECTION_PATTERNS for m in re.findall(p, t)})


def acts(text):
    t = text or ""
    return sorted({name for name, pats in ACTS.items() if any(re.search(p, t, re.I) for p in pats)})
