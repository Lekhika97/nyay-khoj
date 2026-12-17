# Demo queries

All 95 queries below are pre-computed, so they work instantly and also in offline mode. Results come from the current search (meaning + topic check) on the full index (2,622 documents, shown as 1,414 judgments). ★ marks the 12 example pills shown in the app. Regenerate with `python -m src.evaluation.demo_report`.

**Columns:**
- **Top 5 labels:** S = Strong, G = Good, R = Related, for results 1–5.
- **Languages in top 10:** languages of the top 10 judgments (each judgment shown once, in its best-matching language).
- **District orders:** how many of the top 10 are HLDC district court orders.
- **Notice:** the message shown above the results, if any.

## English (37)

| Query | Top 5 labels | Languages in top 10 | District orders | Notice |
|---|---|---|---|---|
| eviction of villagers from reserved forest land ★ | SGRRR | English, Marathi, Hindi, Malayalam, Telugu, Tamil |  | Partial match |
| quashing of criminal proceedings under Section 482 ★ | SSSSS | Marathi, Hindi, English, Tamil |  |  |
| rights of persons with disabilities in public employment ★ | SSSSS | English, Hindi, Malayalam, Tamil |  |  |
| bail application in a theft case ★ | SSSSS | Hindi, English | 9 |  |
| anticipatory bail | SSSSS | English, Hindi | 1 |  |
| dowry death conviction | SSSSG | English, Marathi, Hindi | 1 |  |
| motor accident claim compensation | SSSSS | English, Hindi |  |  |
| cheque dishonour Section 138 Negotiable Instruments Act | SSSSS | English, Gujarati, Telugu, Hindi |  |  |
| arbitration award set aside | SSSSS | English, Marathi |  |  |
| specific performance of agreement to sell | SSSSS | English, Hindi |  |  |
| seniority and promotion of government employees | SSSSS | Malayalam, English, Hindi, Marathi |  |  |
| pension of retired employees | SSSSS | English, Marathi, Hindi, Gujarati, Tamil |  |  |
| murder conviction based on circumstantial evidence | SSSSS | English, Hindi |  |  |
| income tax reassessment notice | SSSRR | English, Hindi, Tamil, Malayalam, Marathi |  |  |
| GST input tax credit | SGGGG | Hindi, English, Punjabi, Malayalam |  |  |
| reservation in promotion | SSSSS | Hindi, English, Gujarati, Punjabi |  |  |
| environmental clearance National Green Tribunal | SSRRR | Hindi, English, Tamil, Malayalam |  | Partial match |
| insolvency resolution process | SSSSS | Tamil, Hindi, English, Malayalam |  |  |
| consumer complaint deficiency in service | SGGGG | English, Hindi, Marathi, Punjabi, Malayalam |  |  |
| land acquisition lapse Section 24 | SSSSS | Telugu, English, Marathi |  |  |
| natural justice opportunity of hearing | SGGGG | Punjabi, Hindi, English, Marathi |  |  |
| quashing FIR inherent powers High Court | SSGGG | Marathi, English, Punjabi |  |  |
| maintenance to wife and children | GGGGG | Hindi, English, Punjabi, Tamil, Telugu, Marathi | 2 | Partial match |
| election petition disqualification | SRRRR | English, Telugu, Hindi, Tamil |  |  |
| bank loan recovery SARFAESI | SSSSS | Hindi, Tamil, Malayalam, English, Punjabi |  |  |
| custodial death compensation | GGGGG | Hindi, Gujarati, English, Telugu, Punjabi, Marathi |  | Partial match |
| child custody | SSSGG | Tamil, Hindi, English, Punjabi, Malayalam |  |  |
| cryptocurrency fraud | RRRRR | Malayalam, English, Punjabi, Hindi, Tamil |  | No judgment mentions cryptocurrency |
| bank loan vasooli | SSSSS | Tamil, Hindi, Malayalam, Punjabi, English |  |  |
| makaan malik kirayedar vivad | SSSSS | Punjabi, Hindi, English, Marathi, Telugu |  |  |
| land acquisition proceedings lapse under Section 24 | SSSSS | Telugu, English, Marathi, Hindi |  |  |
| rights of persons with disabilities in government jobs | SSSSS | Hindi, English, Malayalam, Tamil |  |  |
| arbitration award challenged in court | SSSSG | English, Telugu |  |  |
| principles of natural justice not followed | SSSSS | Hindi, Punjabi, English, Malayalam, Marathi |  |  |
| motor accident compensation to family of deceased | SSSSS | English, Hindi, Marathi |  | Partial match |
| compassionate appointment policy of state government | SGGRR | English, Hindi, Marathi, Malayalam, Tamil, Punjabi, Telugu |  |  |
| bail rejected in dowry death case | SSSSS | Hindi, English, Marathi | 2 |  |

## Hindi (25)

| Query | Top 5 labels | Languages in top 10 | District orders | Notice |
|---|---|---|---|---|
| भूमि अधिग्रहण में मुआवज़े का विवाद ★ | SSSSS | Tamil, Marathi, Gujarati, Hindi |  |  |
| प्राकृतिक न्याय के सिद्धांत का उल्लंघन ★ | SSSSS | Hindi, Punjabi, English, Malayalam, Tamil |  |  |
| दहेज हत्या के आरोपी की ज़मानत ★ | SSSGG | Hindi, English, Punjabi | 4 |  |
| दहेज से जुड़े मामलों में जमानत | SSSSS | Hindi | 6 |  |
| सड़क दुर्घटना में मृत्यु का मुआवज़ा | SSSSS | Hindi, English, Marathi |  |  |
| अग्रिम ज़मानत | SSSSS | Marathi, Hindi, Malayalam, Tamil, English | 4 |  |
| दहेज हत्या | SSSGG | Hindi, English | 2 |  |
| सेवा से बर्खास्तगी | SSSSS | Hindi, English |  |  |
| पेंशन का अधिकार | SSSSS | English, Hindi, Marathi, Tamil, Punjabi |  |  |
| मध्यस्थता अवार्ड | SSSSS | Hindi, Punjabi |  |  |
| आयकर पुनर्मूल्यांकन | SSSGG | English, Hindi, Marathi, Malayalam, Tamil |  |  |
| विकलांग व्यक्तियों के अधिकार | SSSSS | Hindi, English, Telugu, Punjabi, Bengali |  |  |
| राष्ट्रीय हरित न्यायाधिकरण | SSSSR | Hindi, Tamil, English |  |  |
| चोरी के मामले में ज़मानत | SSSSS | Hindi, Tamil | 9 |  |
| जमानत प्रार्थना पत्र निरस्त | SSSSS | Hindi | 9 |  |
| मध्यस्थ निवाडा | SRRRR | Marathi, Hindi |  |  |
| निवृत्तीवेतन | SRRRR | Telugu, Marathi, Hindi, English, Tamil, Punjabi |  |  |
| प्राकृतिक न्याय के सिद्धांतों का उल्लंघन | SSSSS | Hindi, Punjabi, English, Malayalam, Tamil |  |  |
| आपराधिक कार्यवाही रद्द करना धारा 482 | SSSSG | Hindi, English, Marathi, Tamil, Punjabi |  |  |
| विकलांग व्यक्तियों के लिए आरक्षण | SGGGG | Hindi, English, Odia, Punjabi |  |  |
| मध्यस्थता अवार्ड को चुनौती | SSSGG | Hindi, English, Punjabi |  |  |
| अनुकंपा नियुक्ति | SSRRR | Hindi, Marathi, Tamil, English |  |  |
| वन भूमि से बेदखली | SSGGG | English, Hindi, Punjabi, Malayalam, Tamil |  |  |
| चोरी के मामले में ज़मानत याचिका | SSGGG | Tamil, Hindi | 9 |  |
| दहेज हत्या के आरोपी की ज़मानत खारिज | SGGGG | Hindi, English, Tamil, Marathi | 5 | Partial match |

## Hinglish (13)

| Query | Top 5 labels | Languages in top 10 | District orders | Notice |
|---|---|---|---|---|
| zameen adhigrahan ka muavza ★ | SSSSS | Hindi, Punjabi, Marathi, Telugu, Tamil |  |  |
| naukri se barkhast bina jaanch ke ★ | SSSSS | Hindi, Malayalam, English, Tamil |  |  |
| zamanat ki arzi | SSSSS | Hindi | 10 |  |
| zamanat ki arzi kharij | SSSSS | Hindi | 10 |  |
| chori ke case mein zamanat | SSSSS | Hindi, Tamil | 7 |  |
| dahej ke liye pareshan karna | SSSSS | Hindi, English | 5 |  |
| pension nahi mili | SSSSS | Hindi, Marathi, Tamil, English |  |  |
| check bounce ka case | SSSSS | Gujarati, English, Hindi, Marathi, Punjabi | 1 |  |
| sarkari naukri mein aarakshan | SSSSS | Hindi, English, Punjabi, Malayalam, Marathi |  |  |
| court ne FIR radd ki | SSSSS | Punjabi, Marathi, English, Gujarati, Hindi |  |  |
| jungle ki zameen se bedakhli | SSGGG | English, Hindi, Marathi, Malayalam |  |  |
| durghatna mein maut ka muavza | SSSSS | Hindi, English, Marathi |  |  |
| viklang logon ko sarkari naukri mein aarakshan | SGGGG | Hindi, English, Marathi, Telugu |  |  |

## Tamil (6)

| Query | Top 5 labels | Languages in top 10 | District orders | Notice |
|---|---|---|---|---|
| நில கையகப்படுத்தல் இழப்பீடு ★ | SSSSS | Tamil, Marathi, English, Hindi, Telugu |  |  |
| முன் ஜாமீன் | SSSSS | Hindi, Tamil, Marathi, Telugu | 6 |  |
| வரதட்சணை மரணம் | GGGGG | Hindi, English, Marathi | 3 | Partial match |
| ஓய்வூதியம் | SSSSS | Punjabi, Hindi, Tamil, Marathi, Odia, English |  |  |
| நடுவர் தீர்ப்பு | SSSSS | Marathi, Hindi, Telugu, Punjabi |  |  |
| இயற்கை நீதி கொள்கை மீறல் | SSSSS | Hindi, Punjabi, English, Malayalam |  |  |

## Telugu (4)

| Query | Top 5 labels | Languages in top 10 | District orders | Notice |
|---|---|---|---|---|
| భూ సేకరణ పరిహారం ★ | SSSSS | Tamil, Marathi, Telugu, English |  |  |
| ముందస్తు బెయిల్ | SSSSS | Hindi, Tamil, Marathi, English, Telugu | 3 |  |
| పెన్షన్ హక్కు | GGGGG | English, Hindi, Punjabi, Marathi, Tamil |  | Partial match |
| క్రిమినల్ కేసు రద్దు | SSSSS | Telugu, Marathi, Hindi, Malayalam, English |  |  |

## Marathi (2)

| Query | Top 5 labels | Languages in top 10 | District orders | Notice |
|---|---|---|---|---|
| भूसंपादन कलम 24 कालबाह्य ★ | SSSSS | Marathi |  |  |
| नैसर्गिक न्यायाचे उल्लंघन | SRRRR | Hindi, Punjabi, Malayalam, Tamil, Bengali |  |  |

## Topics the collection doesn't cover (honesty demo)

These must show a notice and no Strong label (all pass; see `make traps`).

| Query | Top 5 labels | Notice |
|---|---|---|
| compensation for death in a plane crash | GRRRR | Partial match |
| विमान दुर्घटना में मृत्यु का मुआवज़ा | GRRRR | Partial match |
| cryptocurrency exchange fraud | RRRRR | No judgment mentions cryptocurrency |
| bitcoin dhokhadhadi ka case | RRRRR | No judgment mentions bitcoin (cryptocurrency) |
| satellite launch contract dispute | RRRRR | No judgment mentions satellite, launch |
| permission rules for flying drones | RRRRR | No judgment mentions flying, drones |
| सरोगेसी समझौते का विवाद | RRRRR | No judgment mentions सरोगेसी |
| ragging of students in college hostel | RRRRR | No judgment mentions ragging |

## Suggested 4-minute demo

| Step | Query | What to show |
|---|---|---|
| 1. Hindi → many languages | `भूमि अधिग्रहण में मुआवज़े का विवाद` | Strong matches in Hindi, English, Tamil, Marathi…; one card per judgment with "Also in" links |
| 2. Hinglish | `zameen adhigrahan ka muavza` | the same judgments from romanised Hindi |
| 3. Tamil | `நில கையகப்படுத்தல் இழப்பீடு` | Tamil query, judgments in other languages |
| 4. District court orders | `दहेज से जुड़े मामलों में जमानत` | Supreme Court rulings and original Hindi district bail orders together |
| 5. English → Hindi orders | `bail application in a theft case` | English query finds Hindi district-court theft bail orders |
| 6. Honesty | `cryptocurrency fraud` or `विमान दुर्घटना में मृत्यु का मुआवज़ा` | the notice says the collection has no close match; nothing is labelled Strong |
| 7. Compare | rerun step 2 with *Options → Compare with word-match search* | exact-word search finds little or nothing in other languages |
| 8. Find similar | *Similar judgments* under any result | the same legal issue in other languages, no model call |
