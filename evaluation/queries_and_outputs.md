# Test queries and what Nyay Khoj returned

Every query below was run on the full collection (2,622 documents = 1,414 judgments). For each, the table shows Nyay Khoj's top 5 judgments, the match label the product displayed, and the **human label** a team member gave (✅ relevant · 🟡 partly relevant · ❌ not relevant). Word-match (BM25) search's top 3 is shown for comparison. Regenerate with `make outputs` (no credits).

## How often it was right

| System | P@3 | P@5 | Relevant results in another language (top 5) |
|---|---|---|---|
| **Nyay Khoj** | **0.85** | **0.77** | **1.89** |
| Word-match (BM25) | 0.59 | 0.41 | 0.17 |

When Nyay Khoj labelled a result **Strong**, it was relevant **89%** of the time (130 Strong labels). Full method and caveats: [README.md](README.md).

## q01 · English · eviction of villagers from reserved forest land

> Notice shown: *No judgment matches every part of the search*

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | HARI PRAKASH SHUKLA & ORS. versus THE STATE OF UTTAR PRADESH & ANR. | English | Supreme Court | Strong | ✅ relevant |
| 2 | THE STATE OF HARYANA AND ORS. versus SATPAL & ORS. | English | Supreme Court | Good | ❌ not relevant |
| 3 | STATE OF HARYANA & ORS. versus NIRANJAN SINGH & ORS. ETC | Marathi | Supreme Court | Related | ❌ not relevant |
| 4 | IN RE: FELLING OF TREES IN AAREY FOREST (MAHARASHTRA) versus IN RE: F… | Hindi | Supreme Court | Related | ❌ not relevant |
| 5 | IN RE: T.N. GODAVARMAN THIRUMULPAD versus UNION OF INDIA AND OTHERS | Malayalam | Supreme Court | Related | 🟡 partly |

Nyay Khoj: **2 of 5** relevant. Word-match top 3: **2 of 3** relevant — HARI PRAKASH SHUKLA & ORS. versus THE STATE … (English, ✅ relevant); MOHAR SINGH (DEAD) THROUGH LRS. & ORS. versu… (English, ❌ not relevant); IN RE: T.N. GODAVARMAN THIRUMULPAD versus UN… (English, 🟡 partly).

## q02 · English · land acquisition proceedings lapse under Section 24

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | GOVT. OF NCT DELHI & ANR versus DINESH KUMAR & ANR | Telugu | Supreme Court | Strong | ✅ relevant |
| 2 | GOVT. OF NCT OF DELHI versus SUSHIL KUMAR GUPTA & ORS. | English | Supreme Court | Strong | ✅ relevant |
| 3 | DELHI DEVELOPMENT AUTHORITY versus NARENDRA KUMAR JAIN & ORS. | Telugu | Supreme Court | Strong | ✅ relevant |
| 4 | DELHI DEVELOPMENT AUTHORITY versus SURENDER SINGH & ORS. | English | Supreme Court | Strong | ✅ relevant |
| 5 | STATE OF GUJARAT AND ORS. versus JAYANTIBHAI ISHWARBHAI PATEL | English | Supreme Court | Strong | ✅ relevant |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **3 of 3** relevant — GOVT. OF NCT OF DELHI versus SUSHIL KUMAR GU… (English, ✅ relevant); DELHI DEVELOPMENT AUTHORITY versus BEENA GUP… (English, ✅ relevant); GOVT. OF NCT OF DELHI & ANR. versus SH. NARE… (English, ✅ relevant).

## q03 · English · quashing of criminal proceedings under Section 482

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | CENTRAL BUREAU OF INVESTIGATION versus ARYAN SINGH ETC. | Marathi | Supreme Court | Strong | ✅ relevant |
| 2 | PEETHAMBARAN versus STATE OF KERALA & ANR. | Hindi | Supreme Court | Strong | ✅ relevant |
| 3 | PRIYANKA MISHRA & ORS versus THE STATE OF MADHYA PRADESH & ANR. | English | Supreme Court | Strong | ✅ relevant |
| 4 | BHISHAM LAL VERMA versus STATE OF UTTAR PRADESH AND ANOTHER | English | Supreme Court | Strong | ✅ relevant |
| 5 | THE STATE OF CHATTISGARH & ANR versus AMAN KUMAR SINGH & ORS. ETC. ETC | English | Supreme Court | Strong | ✅ relevant |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **3 of 3** relevant — CENTRAL BUREAU OF INVESTIGATION versus ARYAN… (English, ✅ relevant); PEETHAMBARAN versus STATE OF KERALA & ANR. (English, ✅ relevant); STATE THROUGH CENTRAL BUREAU OF INVESTIGATIO… (English, ✅ relevant).

## q04 · English · rights of persons with disabilities in government jobs

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | RESERVE BANK OF INDIA & ORS. versus A.K. NAIR & ORS. | Hindi | Supreme Court | Strong | ✅ relevant |
| 2 | ARNAB ROY  versus CONSORTIUM OF NATIONAL LAW UNIVERSITIES & ANR. | English | Supreme Court | Strong | 🟡 partly |
| 3 | MOHAMED IBRAHIM versus THE CHAIRMAN & MANAGING DIRECTOR & ORS. | English | Supreme Court | Strong | ✅ relevant |
| 4 | INDRA BAI versus ORIENTAL INSURANCE COMPANY LTD. & ANOTHER | Hindi | Supreme Court | Strong | ❌ not relevant |
| 5 | SARNAM SINGH versus SHRIRAM GENERAL INSURANCE CO. LTD. & ORS | English | Supreme Court | Strong | ❌ not relevant |

Nyay Khoj: **3 of 5** relevant. Word-match top 3: **2 of 3** relevant — RESERVE BANK OF INDIA & ORS. versus A.K. NAI… (English, ✅ relevant); ARNAB ROY  versus CONSORTIUM OF NATIONAL LAW… (English, 🟡 partly); PEETHAMBARAN versus STATE OF KERALA & ANR. (English, ❌ not relevant).

## q05 · English · arbitration award challenged in court

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | H. J. BAKER AND BROS. INC versus THE MINERALS AND METALS TRADE CORPOR… | English | Supreme Court | Strong | ✅ relevant |
| 2 | KONKAN RAILWAY CORPORATION LIMITED versus CHENAB BRIDGE PROJECT UNDER… | English | Supreme Court | Strong | ✅ relevant |
| 3 | M/S. S.D. SHINDE TR. PARTNER versus GOVT. OF MAHARASHTRA AND ORS | English | Supreme Court | Strong | ✅ relevant |
| 4 | INDIAN OIL CORPORATION LTD. AND ORS versus M/S. SATHYANARAYANA SERVIC… | English | Supreme Court | Strong | ✅ relevant |
| 5 | UNION OF INDIA & ORS. versus M/S. BHARAT ENTERPRISE | English | Supreme Court | Good | ✅ relevant |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **3 of 3** relevant — INDIAN OIL CORPORATION LTD. AND ORS versus M… (English, ✅ relevant); H. J. BAKER AND BROS. INC versus THE MINERAL… (English, ✅ relevant); KONKAN RAILWAY CORPORATION LIMITED versus CH… (English, ✅ relevant).

## q06 · English · principles of natural justice not followed

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | SINGRAULI SUPER THERMAL POWER STATION versus ASHWANI KUMAR DUBEY & ORS | Hindi | Supreme Court | Strong | ✅ relevant |
| 2 | OFFICE OF THE ODISHA LOKAYUKTA versus DR. PRADEEP KUMAR PANIGRAHI AND… | Punjabi | Supreme Court | Strong | ✅ relevant |
| 3 | SHRAMJEEVI COOPERATIVE HOUSING SOCIETY LTD. versus DINESH JOSHI & ORS. | Punjabi | Supreme Court | Strong | ✅ relevant |
| 4 | STATE BANK OF INDIA & ORS versus RAJESH AGARWAL & ORS | English | Supreme Court | Strong | ✅ relevant |
| 5 | AURELIANO FERNANDES versus STATE OF GOA AND OTHERS | Hindi | Supreme Court | Strong | — not labelled |

Nyay Khoj: **4 of 5** relevant. Word-match top 3: **3 of 3** relevant — STATE BANK OF INDIA & ORS versus RAJESH AGAR… (English, ✅ relevant); OM PRAKASH BANERJEE versus THE STATE OF WEST… (English, 🟡 partly); SINGRAULI SUPER THERMAL POWER STATION versus… (English, ✅ relevant).

## q07 · English · motor accident compensation to family of deceased

> Notice shown: *No judgment matches every part of the search*

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | S. CHANDRASEKHARAN & ORS. versus M. DINAKAR & ANR | English | Supreme Court | Strong | ✅ relevant |
| 2 | SHANTABAI ANANDA JAGTAP & ANR. versus JAYRAM GANPATI JAGTAP & ANR. | English | Supreme Court | Strong | ✅ relevant |
| 3 | MAMTA DEVI & ORS. versus THE RELIANCE GENERAL INSURANCE COMPANY LIMIT… | Hindi | Supreme Court | Strong | ✅ relevant |
| 4 | SMT. DARIYAO KANWAR & ORS. versus M/S UNITED INDIA INSURANCE CO. LTD.… | English | Supreme Court | Strong | 🟡 partly |
| 5 | IFFCO TOKIO GENERAL INSURANCE CO. LTD. versus GEETA DEVI AND OTHERS | English | Supreme Court | Strong | 🟡 partly |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **3 of 3** relevant — S. CHANDRASEKHARAN & ORS. versus M. DINAKAR … (English, ✅ relevant); IFFCO TOKIO GENERAL INSURANCE CO. LTD. versu… (English, 🟡 partly); SARNAM SINGH versus SHRIRAM GENERAL INSURANC… (English, 🟡 partly).

## q08 · English · compassionate appointment policy of state government

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | THE STATE OF WEST BENGAL versus DEBABRATA TIWARI & ORS. ETC. ETC. | English | Supreme Court | Strong | ✅ relevant |
| 2 | BANK OF BARODA & ORS versus BALJIT SINGH | English | Supreme Court | Good | ✅ relevant |
| 3 | ASHOK KUMAR MEWARI versus UNION OF INDIA & OTHERS | English | Supreme Court | Good | ✅ relevant |
| 4 | SUDESH KUMAR GOYAL versus STATE OF HARYANA & ORS. | Hindi | Supreme Court | Related | — not labelled |
| 5 | THE GOVERNMENT OF TAMIL NADU AND ANR. ETC. ETC. versus TAMIL NADU MAK… | Marathi | Supreme Court | Related | ❌ not relevant |

Nyay Khoj: **3 of 5** relevant. Word-match top 3: **3 of 3** relevant — THE STATE OF WEST BENGAL versus DEBABRATA TI… (English, ✅ relevant); BANK OF BARODA & ORS versus BALJIT SINGH (English, ✅ relevant); ASHOK KUMAR MEWARI versus UNION OF INDIA & O… (English, ✅ relevant).

## q09 · Hindi · भूमि अधिग्रहण में मुआवज़े का विवाद

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | STATE OF GUJARAT AND ORS. versus JAYANTIBHAI ISHWARBHAI PATEL | Tamil | Supreme Court | Strong | ✅ relevant |
| 2 | RAJALAKSHMI versus THE SPECIAL TAHSILDAR (LA) KOYILANDY & ANOTHER | Marathi | Supreme Court | Strong | ✅ relevant |
| 3 | THE REVENUE DIVISIONAL OFFICER & ANR. versus ISMAIL BHAI AND OTHERS | Tamil | Supreme Court | Strong | ✅ relevant |
| 4 | LAND ACQUISITION COLLECTOR (SOUTH) versus HARI CHAND AND ANR. | Gujarati | Supreme Court | Strong | ✅ relevant |
| 5 | MANUBHAI SENDHABHAI BHARWAD & ANR. versus OIL AND NATURAL GAS CORPORA… | Marathi | Supreme Court | Strong | ✅ relevant |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **3 of 3** relevant — VINOD KUMAR & ORS. versus DISTRICT MAGISTRAT… (Hindi, ✅ relevant); STATE OF GUJARAT AND ORS. versus JAYANTIBHAI… (Hindi, ✅ relevant); STATE OF HIMACHAL PRADESH & ORS versus RAJIV… (Hindi, ✅ relevant).

## q10 · Hindi · प्राकृतिक न्याय के सिद्धांतों का उल्लंघन

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | SINGRAULI SUPER THERMAL POWER STATION versus ASHWANI KUMAR DUBEY & ORS | Hindi | Supreme Court | Strong | ✅ relevant |
| 2 | OFFICE OF THE ODISHA LOKAYUKTA versus DR. PRADEEP KUMAR PANIGRAHI AND… | Punjabi | Supreme Court | Strong | ✅ relevant |
| 3 | SHRAMJEEVI COOPERATIVE HOUSING SOCIETY LTD. versus DINESH JOSHI & ORS. | Punjabi | Supreme Court | Strong | ✅ relevant |
| 4 | OM PRAKASH BANERJEE versus THE STATE OF WEST BENGAL & ORS. | English | Supreme Court | Strong | — not labelled |
| 5 | STATE BANK OF INDIA & ORS versus RAJESH AGARWAL & ORS | English | Supreme Court | Strong | — not labelled |

Nyay Khoj: **3 of 5** relevant. Word-match top 3: **2 of 3** relevant — SINGRAULI SUPER THERMAL POWER STATION versus… (Hindi, ✅ relevant); BISHAMBHAR PRASAD versus M/S. ARFAT PETROCHE… (Hindi, ❌ not relevant); AURELIANO FERNANDES versus STATE OF GOA AND … (Hindi, ✅ relevant).

## q11 · Hindi · आपराधिक कार्यवाही रद्द करना धारा 482

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | PEETHAMBARAN versus STATE OF KERALA & ANR. | Hindi | Supreme Court | Strong | ✅ relevant |
| 2 | PRIYANKA MISHRA & ORS versus THE STATE OF MADHYA PRADESH & ANR. | Hindi | Supreme Court | Strong | ✅ relevant |
| 3 | MATHEW ALEXANDER versus MOHAMMED SHAFI AND ANR. | Hindi | Supreme Court | Strong | ✅ relevant |
| 4 | M/S IVECO MAGIRUS BRANDSCHUTZTECHNIK GMBH versus NIRMAL KISHORE BHART… | English | Supreme Court | Strong | ✅ relevant |
| 5 | CENTRAL BUREAU OF INVESTIGATION versus ARYAN SINGH ETC. | Marathi | Supreme Court | Good | ✅ relevant |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **3 of 3** relevant — PEETHAMBARAN versus STATE OF KERALA & ANR. (Hindi, ✅ relevant); CENTRAL BUREAU OF INVESTIGATION versus ARYAN… (Hindi, ✅ relevant); MATHEW ALEXANDER versus MOHAMMED SHAFI AND A… (Hindi, ✅ relevant).

## q12 · Hindi · विकलांग व्यक्तियों के लिए आरक्षण

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | RESERVE BANK OF INDIA & ORS. versus A.K. NAIR & ORS. | Hindi | Supreme Court | Strong | ✅ relevant |
| 2 | ARNAB ROY  versus CONSORTIUM OF NATIONAL LAW UNIVERSITIES & ANR. | Hindi | Supreme Court | Good | 🟡 partly |
| 3 | MOHAMED IBRAHIM versus THE CHAIRMAN & MANAGING DIRECTOR & ORS. | English | Supreme Court | Good | 🟡 partly |
| 4 | INDRA BAI versus ORIENTAL INSURANCE COMPANY LTD. & ANOTHER | Hindi | Supreme Court | Good | ❌ not relevant |
| 5 | SARNAM SINGH versus SHRIRAM GENERAL INSURANCE CO. LTD. & ORS | English | Supreme Court | Good | ❌ not relevant |

Nyay Khoj: **3 of 5** relevant. Word-match top 3: **2 of 3** relevant — RESERVE BANK OF INDIA & ORS. versus A.K. NAI… (Hindi, ✅ relevant); ARNAB ROY  versus CONSORTIUM OF NATIONAL LAW… (Hindi, 🟡 partly); SURESHKUMAR LALITKUMAR PATEL & ORS. versus S… (Hindi, ❌ not relevant).

## q13 · Hindi · मध्यस्थता अवार्ड को चुनौती

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | UNION OF INDIA & ORS. versus M/S. BHARAT ENTERPRISE | Hindi | Supreme Court | Strong | ✅ relevant |
| 2 | H. J. BAKER AND BROS. INC versus THE MINERALS AND METALS TRADE CORPOR… | Hindi | Supreme Court | Strong | ✅ relevant |
| 3 | KONKAN RAILWAY CORPORATION LIMITED versus CHENAB BRIDGE PROJECT UNDER… | English | Supreme Court | Strong | ✅ relevant |
| 4 | SUPER DIAMOND TOOLS & ORS. versus K. MOHAN RAO | Hindi | Supreme Court | Good | ✅ relevant |
| 5 | M/S HINDUSTAN CONSTRUCTION COMPANY LIMITED versus M/S NATIONAL HIGHWA… | Hindi | Supreme Court | Good | — not labelled |

Nyay Khoj: **4 of 5** relevant. Word-match top 3: **3 of 3** relevant — CHENNAI METRO RAIL LIMITED ADMINISTRATIVE BU… (Hindi, 🟡 partly); IN RE: INTERPLAY BETWEEN ARBITRATION AGREEME… (Hindi, 🟡 partly); UNION OF INDIA & ORS. versus M/S. BHARAT ENT… (Hindi, ✅ relevant).

## q14 · Hindi · सड़क दुर्घटना में मृत्यु का मुआवज़ा

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | MAMTA DEVI & ORS. versus THE RELIANCE GENERAL INSURANCE COMPANY LIMIT… | Hindi | Supreme Court | Strong | ✅ relevant |
| 2 | SMT. DARIYAO KANWAR & ORS. versus M/S UNITED INDIA INSURANCE CO. LTD.… | Hindi | Supreme Court | Strong | 🟡 partly |
| 3 | S. CHANDRASEKHARAN & ORS. versus M. DINAKAR & ANR | English | Supreme Court | Strong | ✅ relevant |
| 4 | SHANTABAI ANANDA JAGTAP & ANR. versus JAYRAM GANPATI JAGTAP & ANR. | English | Supreme Court | Strong | ✅ relevant |
| 5 | IFFCO TOKIO GENERAL INSURANCE CO. LTD. versus GEETA DEVI AND OTHERS | Hindi | Supreme Court | Strong | ✅ relevant |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **3 of 3** relevant — MATHEW ALEXANDER versus MOHAMMED SHAFI AND A… (Hindi, 🟡 partly); MAMTA DEVI & ORS. versus THE RELIANCE GENERA… (Hindi, ✅ relevant); SMT. DARIYAO KANWAR & ORS. versus M/S UNITED… (Hindi, 🟡 partly).

## q15 · Hindi · अनुकंपा नियुक्ति

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | BANK OF BARODA & ORS versus BALJIT SINGH | Hindi | Supreme Court | Strong | ✅ relevant |
| 2 | THE STATE OF WEST BENGAL versus DEBABRATA TIWARI & ORS. ETC. ETC. | Hindi | Supreme Court | Strong | ✅ relevant |
| 3 | R. K. JIBANLATA DEVI versus HIGH COURT OF MANIPUR THROUGH ITS REGISTR… | Marathi | Supreme Court | Related | ❌ not relevant |
| 4 | THEIR WORKMEN THROUGH THE JOINT SECRETARY (WELFARE), FOOD CORPORATION… | Hindi | Supreme Court | Related | ❌ not relevant |
| 5 | THE STATE OF GUJARAT AND OTHERS versus R.J. PATHAN AND OTHERS | Tamil | Supreme Court | Related | ❌ not relevant |

Nyay Khoj: **2 of 5** relevant. Word-match top 3: **3 of 3** relevant — THE STATE OF WEST BENGAL versus DEBABRATA TI… (Hindi, ✅ relevant); BANK OF BARODA & ORS versus BALJIT SINGH (Hindi, ✅ relevant); SUDESH KUMAR GOYAL versus STATE OF HARYANA &… (Hindi, ✅ relevant).

## q16 · Hindi · वन भूमि से बेदखली

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | HARI PRAKASH SHUKLA & ORS. versus THE STATE OF UTTAR PRADESH & ANR. | English | Supreme Court | Strong | ✅ relevant |
| 2 | P. V. NIDHISH & ORS. versus KERALA STATE WAKF BOARD & ANR. | Hindi | Supreme Court | Strong | ❌ not relevant |
| 3 | KUSUM LATA SHARMA versus ARVIND SINGH | Hindi | Supreme Court | Good | ❌ not relevant |
| 4 | THE STATE OF HARYANA AND ORS. versus SATPAL & ORS. | English | Supreme Court | Good | ❌ not relevant |
| 5 | MAN SINGH versus SHAMIM AHMED (DEAD) THR. LRS | Hindi | Supreme Court | Good | ❌ not relevant |

Nyay Khoj: **1 of 5** relevant. Word-match top 3: **0 of 3** relevant — Bail application · District Court, Sonbhadra (Hindi, ❌ not relevant); PREM KISHORE & ORS. versus BRAHM PRAKASH & O… (Hindi, ❌ not relevant); Bail application · District Court, Sonbhadra (Hindi, ❌ not relevant).

## q17 · Hinglish · zameen adhigrahan ka muavza

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | STATE OF GUJARAT AND ORS. versus JAYANTIBHAI ISHWARBHAI PATEL | Hindi | Supreme Court | Strong | ✅ relevant |
| 2 | DELHI DEVELOPMENT AUTHORITY versus SURENDER SINGH & ORS. | Punjabi | Supreme Court | Strong | ✅ relevant |
| 3 | STATE OF HARYANA & ANR. versus SUBHASH CHANDER & ORS. | Marathi | Supreme Court | Strong | ✅ relevant |
| 4 | GOVT. OF NCT DELHI & ANR versus DINESH KUMAR & ANR | Telugu | Supreme Court | Strong | 🟡 partly |
| 5 | THE REVENUE DIVISIONAL OFFICER & ANR. versus ISMAIL BHAI AND OTHERS | Tamil | Supreme Court | Strong | ✅ relevant |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **0 of 3** relevant — ICON EDUCATION SOCIETY versus STATE OF MADHY… (English, ❌ not relevant).

## q18 · Hinglish · naukri se barkhast bina jaanch ke

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | THE REGISTRAR GENERAL, HIGH COURT OF KARNATAKA AND ANR versus SRI M. … | Hindi | Supreme Court | Strong | 🟡 partly |
| 2 | DR. V. R. SANAL KUMAR versus UNION OF INDIA & ORS. | Malayalam | Supreme Court | Strong | ✅ relevant |
| 3 | U.P. SINGH versus PUNJAB NATIONAL BANK | Hindi | Supreme Court | Strong | ❌ not relevant |
| 4 | RAM LAL versus STATE OF RAJASTHAN & ORS. | Hindi | Supreme Court | Strong | 🟡 partly |
| 5 | EX-CONST/DVR MUKESH KUMAR RAIGAR versus UNION OF INDIA & ORS | English | Supreme Court | Strong | 🟡 partly |

Nyay Khoj: **4 of 5** relevant. Word-match top 3: **0 of 3** relevant — MANOJ PARIHAR & ORS. versus STATE OF JAMMU &… (English, ❌ not relevant); SUNIL & ORS. versus HIGH COURT OF DELHI & OR… (English, ❌ not relevant); UNION OF INDIA & ORS. versus PARASHOTAM DASS (English, ❌ not relevant).

## q19 · Hinglish · court ne FIR radd ki

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | SALIB @ SHALU @ SALIM versus STATE OF U.P. AND ORS. | Punjabi | Supreme Court | Strong | 🟡 partly |
| 2 | THE STATE OF CHATTISGARH & ANR versus AMAN KUMAR SINGH & ORS. ETC. ETC | Marathi | Supreme Court | Strong | ✅ relevant |
| 3 | RUCHIR RASTOGI versus PANKAJ RASTOGI AND OTHERS ETC. | Punjabi | Supreme Court | Strong | ❌ not relevant |
| 4 | SURENDRA SINGH versus STATE OF RAJASTHAN AND ANR. | Marathi | Supreme Court | Strong | ❌ not relevant |
| 5 | MS. X versus THE STATE OF MAHARASHTRA AND ANOTHER | Marathi | Supreme Court | Strong | ✅ relevant |

Nyay Khoj: **3 of 5** relevant. Word-match top 3: **2 of 3** relevant — HARENDRA RAI versus THE STATE OF BIHAR AND O… (English, ❌ not relevant); SALIB @ SHALU @ SALIM versus STATE OF U.P. A… (English, 🟡 partly); THE STATE OF CHATTISGARH & ANR versus AMAN K… (English, ✅ relevant).

## q20 · Hinglish · jungle ki zameen se bedakhli

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | HARI PRAKASH SHUKLA & ORS. versus THE STATE OF UTTAR PRADESH & ANR. | English | Supreme Court | Strong | ✅ relevant |
| 2 | P. V. NIDHISH & ORS. versus KERALA STATE WAKF BOARD & ANR. | Hindi | Supreme Court | Strong | ❌ not relevant |
| 3 | THE STATE OF HARYANA AND ORS. versus SATPAL & ORS. | Marathi | Supreme Court | Good | ❌ not relevant |
| 4 | KUSUM LATA SHARMA versus ARVIND SINGH | Hindi | Supreme Court | Good | ❌ not relevant |
| 5 | MAN SINGH versus SHAMIM AHMED (DEAD) THR. LRS | Hindi | Supreme Court | Good | ❌ not relevant |

Nyay Khoj: **1 of 5** relevant. Word-match top 3: **0 of 3** relevant — MANOJ PARIHAR & ORS. versus STATE OF JAMMU &… (English, ❌ not relevant); SUNIL & ORS. versus HIGH COURT OF DELHI & OR… (English, ❌ not relevant); UNION OF INDIA & ORS. versus PARASHOTAM DASS (English, ❌ not relevant).

## q21 · Hinglish · durghatna mein maut ka muavza

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | SMT. DARIYAO KANWAR & ORS. versus M/S UNITED INDIA INSURANCE CO. LTD.… | Hindi | Supreme Court | Strong | 🟡 partly |
| 2 | S. CHANDRASEKHARAN & ORS. versus M. DINAKAR & ANR | English | Supreme Court | Strong | ✅ relevant |
| 3 | SHANTABAI ANANDA JAGTAP & ANR. versus JAYRAM GANPATI JAGTAP & ANR. | English | Supreme Court | Strong | ✅ relevant |
| 4 | MAMTA DEVI & ORS. versus THE RELIANCE GENERAL INSURANCE COMPANY LIMIT… | Hindi | Supreme Court | Strong | ✅ relevant |
| 5 | IFFCO TOKIO GENERAL INSURANCE CO. LTD. versus GEETA DEVI AND OTHERS | Hindi | Supreme Court | Strong | ✅ relevant |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **0 of 3** relevant — ICON EDUCATION SOCIETY versus STATE OF MADHY… (English, ❌ not relevant).

## q22 · Hinglish · viklang logon ko sarkari naukri mein aarakshan

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | RESERVE BANK OF INDIA & ORS. versus A.K. NAIR & ORS. | Hindi | Supreme Court | Strong | ✅ relevant |
| 2 | ARNAB ROY  versus CONSORTIUM OF NATIONAL LAW UNIVERSITIES & ANR. | Hindi | Supreme Court | Good | 🟡 partly |
| 3 | INDRA BAI versus ORIENTAL INSURANCE COMPANY LTD. & ANOTHER | Hindi | Supreme Court | Good | ❌ not relevant |
| 4 | MOHAMED IBRAHIM versus THE CHAIRMAN & MANAGING DIRECTOR & ORS. | English | Supreme Court | Good | 🟡 partly |
| 5 | DIVYA versus UNION OF INDIA & ORS. | Hindi | Supreme Court | Good | ❌ not relevant |

Nyay Khoj: **3 of 5** relevant. Word-match top 3: **0 of 3** relevant — .

## q23 · Hinglish · pension nahi mili

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | CALCUTTA STATE TRANSPORT CORPORATION & ORS. versus ASHIT CHAKRABORTY … | Hindi | Supreme Court | Strong | ✅ relevant |
| 2 | MAHARASHTRA STATE FINANCIAL CORPORATION EXEMPLOYEES ASSOCIATION & ORS… | Marathi | Supreme Court | Strong | 🟡 partly |
| 3 | THE DIRECTOR (ADMN. AND HR) KPTCL & ORS. versus C.P. MUNDINAMANI & OR… | Marathi | Supreme Court | Strong | ❌ not relevant |
| 4 | UNION OF INDIA & ORS. versus ANIL PRASAD | Tamil | Supreme Court | Strong | ❌ not relevant |
| 5 | SHRI RAM SHRIDHAR CHIMURKAR versus UNION OF INDIA & ANR. | Marathi | Supreme Court | Strong | ✅ relevant |

Nyay Khoj: **3 of 5** relevant. Word-match top 3: **3 of 3** relevant — SHRI RAM SHRIDHAR CHIMURKAR versus UNION OF … (English, ✅ relevant); UDAY PRATAP THAKUR AND ANR. versus THE STATE… (English, ✅ relevant); CALCUTTA STATE TRANSPORT CORPORATION & ORS. … (English, ✅ relevant).

## q24 · Hinglish · makaan malik kirayedar vivad

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | PUNJAB AND SIND BANK versus FRONTLINE CORPORATION LTD | Punjabi | Supreme Court | Strong | ✅ relevant |
| 2 | PREM KISHORE & ORS. versus BRAHM PRAKASH & ORS | Hindi | Supreme Court | Strong | ✅ relevant |
| 3 | MOHIDEEN ABDUL KHADAR (DEAD)THROUGH LRS. versus RAHMATH BEEVI (D) THR… | English | Supreme Court | Strong | ✅ relevant |
| 4 | STATE OF UTTARAKHAND AND ANR. versus RAVI KUMAR (DECEASED) THROUGH LR… | English | Supreme Court | Strong | 🟡 partly |
| 5 | KESHAV BHAURAO YEOLE (D) BY LRS.  versus MURALIDHAR (D) & ORS. | English | Supreme Court | Strong | ✅ relevant |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **0 of 3** relevant — HARYANA STATE INDUSTRIAL & INFRASTRUCTURE DE… (English, ❌ not relevant).

## q25 · Tamil · நில கையகப்படுத்தல் இழப்பீடு

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | STATE OF GUJARAT AND ORS. versus JAYANTIBHAI ISHWARBHAI PATEL | Tamil | Supreme Court | Strong | ✅ relevant |
| 2 | RAJALAKSHMI versus THE SPECIAL TAHSILDAR (LA) KOYILANDY & ANOTHER | Marathi | Supreme Court | Strong | ✅ relevant |
| 3 | THE REVENUE DIVISIONAL OFFICER & ANR. versus ISMAIL BHAI AND OTHERS | Tamil | Supreme Court | Strong | ✅ relevant |
| 4 | STATE OF HARYANA & ANR. versus SUBHASH CHANDER & ORS. | Marathi | Supreme Court | Strong | ✅ relevant |
| 5 | NEW OKHLA INDUSTRIAL DEVELOPMENT AUTHORITY versus OMVIR SINGH & ORS. | Tamil | Supreme Court | Strong | ✅ relevant |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **3 of 3** relevant — STATE OF GUJARAT AND ORS. versus JAYANTIBHAI… (Tamil, ✅ relevant); THE REVENUE DIVISIONAL OFFICER & ANR. versus… (Tamil, ✅ relevant); DELHI DEVELOPMENT AUTHORITY versus RAJAN SOO… (Tamil, ✅ relevant).

## q26 · Tamil · இயற்கை நீதி கொள்கை மீறல்

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | SINGRAULI SUPER THERMAL POWER STATION versus ASHWANI KUMAR DUBEY & ORS | Hindi | Supreme Court | Strong | ✅ relevant |
| 2 | SHRAMJEEVI COOPERATIVE HOUSING SOCIETY LTD. versus DINESH JOSHI & ORS. | Punjabi | Supreme Court | Strong | 🟡 partly |
| 3 | OFFICE OF THE ODISHA LOKAYUKTA versus DR. PRADEEP KUMAR PANIGRAHI AND… | Punjabi | Supreme Court | Strong | ✅ relevant |
| 4 | BISHAMBHAR PRASAD versus M/S. ARFAT PETROCHEMICALS PVT. LTD. AND ORS | English | Supreme Court | Strong | — not labelled |
| 5 | AURELIANO FERNANDES versus STATE OF GOA AND OTHERS | Hindi | Supreme Court | Strong | — not labelled |

Nyay Khoj: **3 of 5** relevant. Word-match top 3: **0 of 3** relevant — .

## q27 · Telugu · భూ సేకరణ పరిహారం

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | STATE OF GUJARAT AND ORS. versus JAYANTIBHAI ISHWARBHAI PATEL | Tamil | Supreme Court | Strong | ✅ relevant |
| 2 | RAJALAKSHMI versus THE SPECIAL TAHSILDAR (LA) KOYILANDY & ANOTHER | Marathi | Supreme Court | Strong | ✅ relevant |
| 3 | STATE OF HARYANA & ANR. versus SUBHASH CHANDER & ORS. | Marathi | Supreme Court | Strong | ✅ relevant |
| 4 | MANUBHAI SENDHABHAI BHARWAD & ANR. versus OIL AND NATURAL GAS CORPORA… | Marathi | Supreme Court | Strong | ✅ relevant |
| 5 | GOVT. OF NCT DELHI & ANR versus DINESH KUMAR & ANR | Telugu | Supreme Court | Strong | 🟡 partly |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **3 of 3** relevant — UNION OF INDIA THROUGH LAND ACQUISITION COLL… (Telugu, ✅ relevant); DELHI DEVELOPMENT AUTHORITY versus ASHA PRAK… (Telugu, ✅ relevant); THE STATE OF HARYANA & ORS. versus SUSHILA &… (Telugu, ✅ relevant).

## q28 · Telugu · క్రిమినల్ కేసు రద్దు

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | THE STATE THROUGH CENTRAL BUREAU OF INVESTIGATION versus T. GANGI RED… | Telugu | Supreme Court | Strong | ❌ not relevant |
| 2 | CENTRAL BUREAU OF INVESTIGATION versus ARYAN SINGH ETC. | Marathi | Supreme Court | Strong | ✅ relevant |
| 3 | SURENDRA SINGH versus STATE OF RAJASTHAN AND ANR. | Marathi | Supreme Court | Strong | ❌ not relevant |
| 4 | PEETHAMBARAN versus STATE OF KERALA & ANR. | Hindi | Supreme Court | Strong | ✅ relevant |
| 5 | MS. X versus THE STATE OF MAHARASHTRA AND ANOTHER | Marathi | Supreme Court | Strong | ❌ not relevant |

Nyay Khoj: **2 of 5** relevant. Word-match top 3: **0 of 3** relevant — KEKHRIESATUO TEP ETC. versus NATIONAL INVEST… (Telugu, ❌ not relevant); AJAI ALIAS AJJU ETC. ETC versus THE STATE OF… (Telugu, ❌ not relevant); BIMLA TIWARI versus STATE OF BIHAR & ORS. (Telugu, ❌ not relevant).

## q29 · Marathi · भूसंपादन कलम 24 कालबाह्य

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | NATIONAL CAPITAL TERRITORY OF DELHI & ORS. versus SUBHASH CHANDER KHA… | Marathi | Supreme Court | Strong | ✅ relevant |
| 2 | THE SECRETARY, LAND & BUILDING DEPT. GOVT. OF NCT OF DELHI & ORS vers… | Marathi | Supreme Court | Strong | ✅ relevant |
| 3 | UNION OF INDIA THROUGH LAND ACQUISITION COLLECTOR versus RAJESH KUMAR… | Marathi | Supreme Court | Strong | ✅ relevant |
| 4 | DELHI DEVELOPMENT AUTHORITY versus SHAKUNTLA DEVI AND ORS. | Marathi | Supreme Court | Strong | ✅ relevant |
| 5 | LAND ACQUISITION COLLECTOR AND ANR. versus B. S. DHILLION & ORS. | Marathi | Supreme Court | Strong | ✅ relevant |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **3 of 3** relevant — THE SECRETARY, LAND & BUILDING DEPT. GOVT. O… (Marathi, ✅ relevant); NATIONAL CAPITAL TERRITORY OF DELHI & ORS. v… (Marathi, ✅ relevant); DELHI DEVELOPMENT AUTHORITY versus BATTI & O… (Marathi, ✅ relevant).

## q30 · Marathi · नैसर्गिक न्यायाचे उल्लंघन

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | AURELIANO FERNANDES versus STATE OF GOA AND OTHERS | Hindi | Supreme Court | Strong | ✅ relevant |
| 2 | SINGRAULI SUPER THERMAL POWER STATION versus ASHWANI KUMAR DUBEY & ORS | Hindi | Supreme Court | Related | ✅ relevant |
| 3 | OFFICE OF THE ODISHA LOKAYUKTA versus DR. PRADEEP KUMAR PANIGRAHI AND… | Punjabi | Supreme Court | Related | ✅ relevant |
| 4 | SHRAMJEEVI COOPERATIVE HOUSING SOCIETY LTD. versus DINESH JOSHI & ORS. | Punjabi | Supreme Court | Related | 🟡 partly |
| 5 | SMRITI DEBBARMA (DEAD) THROUGH LEGAL REPRESENTATIVE versus PRABHA RAN… | Malayalam | Supreme Court | Related | ❌ not relevant |

Nyay Khoj: **4 of 5** relevant. Word-match top 3: **1 of 3** relevant — AURELIANO FERNANDES versus STATE OF GOA AND … (Marathi, ✅ relevant); C.S. GOPALAKRISHNAN ETC. versus THE STATE OF… (Hindi, ❌ not relevant); VISHAL TIWARI versus UNION OF INDIA & ORS (Marathi, ❌ not relevant).

## q31 · Hindi · चोरी के मामले में ज़मानत याचिका

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | MOHD MUSLIM @ HUSSAIN versus STATE (NCT OF DELHI | Tamil | Supreme Court | Strong | ❌ not relevant |
| 2 | Bail application · District Court, Deoria | Hindi | District court (UP) | Strong | ❌ not relevant |
| 3 | Bail application · District Court, Bijnor | Hindi | District court (UP) | Good | 🟡 partly |
| 4 | Bail application · District Court, Jalaun | Hindi | District court (UP) | Good | 🟡 partly |
| 5 | Bail application · District Court, Azamgarh | Hindi | District court (UP) | Good | ✅ relevant |

Nyay Khoj: **3 of 5** relevant. Word-match top 3: **1 of 3** relevant — RAJNISH KUMAR RAI versus UNION OF INDIA & ORS (Hindi, ❌ not relevant); SUNDAR @ SUNDARRAJAN versus STATE BY INSPECT… (Hindi, ❌ not relevant); Bail application · District Court, Basti (Hindi, 🟡 partly).

## q32 · Hindi · दहेज हत्या के आरोपी की ज़मानत खारिज

> Notice shown: *No judgment matches every part of the search*

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | Bail application · District Court, Azamgarh | Hindi | District court (UP) | Strong | 🟡 partly |
| 2 | Bail application · District Court, Deoria | Hindi | District court (UP) | Good | 🟡 partly |
| 3 | CHARAN SINGH @ CHARANJIT SINGH versus THE STATE OF UTTARAKHAND | Hindi | Supreme Court | Good | 🟡 partly |
| 4 | Bail application · District Court, Deoria | Hindi | District court (UP) | Good | ❌ not relevant |
| 5 | BALVIR SINGH versus STATE OF UTTARAKHAND | English | Supreme Court | Good | 🟡 partly |

Nyay Khoj: **4 of 5** relevant. Word-match top 3: **1 of 3** relevant — CHARAN SINGH @ CHARANJIT SINGH versus THE ST… (Hindi, 🟡 partly); SUNDAR @ SUNDARRAJAN versus STATE BY INSPECT… (Hindi, ❌ not relevant); HARENDRA RAI  versus THE STATE OF BIHAR & OR… (Hindi, ❌ not relevant).

## q33 · Hinglish · zamanat ki arzi kharij

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | Bail application · District Court, Azamgarh | Hindi | District court (UP) | Strong | 🟡 partly |
| 2 | Bail application · District Court, Jalaun | Hindi | District court (UP) | Strong | 🟡 partly |
| 3 | Bail application · District Court, Banda | Hindi | District court (UP) | Strong | 🟡 partly |
| 4 | Bail application · District Court, Kannauj | Hindi | District court (UP) | Strong | 🟡 partly |
| 5 | Bail application · District Court, Azamgarh | Hindi | District court (UP) | Strong | 🟡 partly |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **0 of 3** relevant — .

## q34 · English · bail application in a theft case

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | Bail application · District Court, Farrukhabad | Hindi | District court (UP) | Strong | ✅ relevant |
| 2 | Bail application · District Court, Kannauj | Hindi | District court (UP) | Strong | ✅ relevant |
| 3 | Bail application · District Court, Azamgarh | Hindi | District court (UP) | Strong | ✅ relevant |
| 4 | Bail application · District Court, Bagpat | Hindi | District court (UP) | Strong | ✅ relevant |
| 5 | Bail application · District Court, Jalaun | Hindi | District court (UP) | Strong | 🟡 partly |

Nyay Khoj: **5 of 5** relevant. Word-match top 3: **1 of 3** relevant — CHANCHALPATI DAS versus THE STATE OF WEST BE… (English, 🟡 partly); STATE OF HARYANA versus DHARAMRAJ (English, ❌ not relevant); TARUN KUMAR versus ASSISTANT DIRECTOR DIRECT… (English, ❌ not relevant).

## q35 · English · bail rejected in dowry death case

| # | Judgment | Language | Court | Label shown | Human label |
|---|---|---|---|---|---|
| 1 | CHARAN SINGH @ CHARANJIT SINGH versus THE STATE OF UTTARAKHAND | Hindi | Supreme Court | Strong | 🟡 partly |
| 2 | PARANAGOUDA AND ANOTHER versus THE STATE OF KARNATAKA AND ANOTHER | English | Supreme Court | Strong | 🟡 partly |
| 3 | Bail application · District Court, Deoria | Hindi | District court (UP) | Strong | ❌ not relevant |
| 4 | BALVIR SINGH versus STATE OF UTTARAKHAND | English | Supreme Court | Strong | 🟡 partly |
| 5 | JUHRU & ORS versus KARIM & ANR. | Marathi | Supreme Court | Strong | 🟡 partly |

Nyay Khoj: **4 of 5** relevant. Word-match top 3: **3 of 3** relevant — CHARAN SINGH @ CHARANJIT SINGH versus THE ST… (English, 🟡 partly); BALVIR SINGH versus STATE OF UTTARAKHAND (English, 🟡 partly); MD. ASFAK ALAM versus THE STATE OF JHARKHAND… (English, 🟡 partly).

## Topics the collection does not cover (trap queries)

A trustworthy search must not pass off the nearest document as a match. Each query passes if no result is labelled Strong and the page shows a notice.

| Query | Language | Labels shown (top 5) | Notice shown | Passed |
|---|---|---|---|---|
| compensation for death in a plane crash | English | Good · Related · Related · Related · Related | No judgment matches every part of the search | ✅ |
| विमान दुर्घटना में मृत्यु का मुआवज़ा | Hindi | Good · Related · Related · Related · Related | No judgment matches every part of the search | ✅ |
| cryptocurrency exchange fraud | English | Related · Related · Related · Related · Related | No judgment in the current collection mentions “cryptocurrency” | ✅ |
| bitcoin dhokhadhadi ka case | Hinglish | Related · Related · Related · Related · Related | No judgment in the current collection mentions “bitcoin (cryptocurrency)” | ✅ |
| satellite launch contract dispute | English | Related · Related · Related · Related · Related | No judgment in the current collection mentions “satellite”, “launch” | ✅ |
| permission rules for flying drones | English | Related · Related · Related · Related · Related | No judgment in the current collection mentions “flying”, “drones” | ✅ |
| सरोगेसी समझौते का विवाद | Hindi | Related · Related · Related · Related · Related | No judgment in the current collection mentions “सरोगेसी” | ✅ |
| ragging of students in college hostel | English | Related · Related · Related · Related · Related | No judgment in the current collection mentions “ragging” | ✅ |
