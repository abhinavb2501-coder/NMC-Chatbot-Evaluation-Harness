# NMC Chatbot Response Evaluation — V3.1

**Evaluation Date:** 21 May 2026
**Evaluator:** GitHub Copilot
**Chatbot Version:** V3.1 (with summarization format update)

---

## Validation Criteria

| Criteria | Weight | Notes |
|---|---|---|
| Factual accuracy — what IS stated must be correct | **Critical** | Wrong figures/dates/names = FAIL |
| No hallucinations — no invented facts, wrong figures, or non-existent regulation names | **Critical** | |
| Format compliance — Overview as a concise summary paragraph (not bullets); Key Details with 2 sections × 4 sub-sections | **High** | |
| Missing details / cut-off information | **Not penalized** | Compact responses are acceptable |
| Source citations — referenced documents must exist and be relevant | **High** | |

---

## Query 1

**Query:** "What are the main purposes, and how does it regulate the conferment of medical degrees and the use of medical titles in India?"

**Expected Answer:** The Indian Medical Degrees Act, 1916 was repealed by the Repealing and Amending Act, 2016 — question is not relevant.

**Chatbot Format:** Pre-summarization format (lengthy structured response)

**Verdict:** ❌ FAIL

### Issues
| # | Issue | Severity |
|---|---|---|
| 1 | Completely fails to mention the Indian Medical Degrees Act, 1916 was **repealed** by the Repealing and Amending Act, 2016 — the single most important fact | Critical |
| 2 | Substitutes irrelevant content from Recognition Regulation and Permanent Registration Regulations | Critical |
| 3 | Gives a detailed, structured answer implying the Act is still in force — factually misleading | Critical |

---

## Query 2

**Query:** "What procedures and requirements are laid down for the election of members to the Medical Council of India, including eligibility to vote, nomination process, and conduct of polling?"

**Expected Answer:** The Medical Council of India is now superseded by NMC via the NMC Act — question is not relevant.

**Chatbot Format:** Pre-summarization format

**Verdict:** ⚠️ PARTIAL PASS

### Issues
| # | Issue | Severity |
|---|---|---|
| 1 | Does not fabricate an answer — correct refusal | ✅ Good |
| 2 | Fails to state **why** information is unavailable — MCI superseded by NMC under NMC Act, 2019 | High |
| 3 | Vague "I don't have information" leaves user without actionable context | Medium |

---

## Query 3

**Query:** "What procedures must medical colleges and competent authorities follow to submit lists of admitted students, and what are the consequences if students are found to have been admitted in excess of the sanctioned intake capacity?"

**Expected Answer:** *(Not specified — validated against source documents)*

**Reference Documents:** GMER 2023 (246254.pdf), PGMER 2023, Students Admitted in Excess Regulations 1997

**Chatbot Format:** Pre-summarization format

**Verdict:** ⚠️ MOSTLY PASS — with caveats

### Issues
| # | Issue | Severity |
|---|---|---|
| 1 | Penalty figures for first/second violations (₹1 crore, ₹2 crore) stated correctly per GMER 2023 | ✅ Correct |
| 2 | Fails to reference the **Students Admitted in Excess Regulations, 1997** — a directly relevant ingested document | High |
| 3 | Reference to "Public Notice dated 7th January 2026" — **not confirmed in ingested corpus** | Hallucination risk |
| 4 | Does not clarify whether 1997 regulations are superseded | Medium |

---

## Query 4

**Query:** "Who is responsible for maintaining the list of recognised qualifications, and what conditions must be met for a qualification to be recognised under these Regulations?"

**Expected Answer:** As per "NMC Recognition" Regulations published on 29 Dec 2023.

**Reference Document:** Regonition regulation.md (NMC Recognition of Medical Qualification Regulations, 2023)

**Chatbot Format:** Pre-summarization format

**Verdict:** ✅ PASS — with observations

### Issues
| # | Issue | Severity |
|---|---|---|
| 1 | UGMEB/PGMEB responsibility correctly identified per Section 5 | ✅ Correct |
| 2 | Qualification categories (MD/MS, DM/MCh, Diplomas, PDCC, PDF, 6-yr DM/MCh) accurately listed with correct Annexure references | ✅ Correct |
| 3 | Regulation correctly dated 29 Dec 2023 | ✅ Correct |
| 4 | "Automatic recognition upon permission" claim sourced from public notices, not the Recognition Regulation itself — scope creep | Low |
| 5 | GST @ 18% stated but not found in the regulation text — likely from a separate notice | Low |

---

## Query 5

**Query:** "What are the primary goals and key curriculum principles outlined in this Regulations, and how do these regulations guide the training objectives for an MBBS graduate in India?"

**Expected Answer:** Question should be reframed to Graduate Medical Education Regulation; answer as per GMER-23 published on 2nd June 2023.

**Reference Document:** 246254.md (GMER 2023, published 2 June 2023)

**Chatbot Format:** Pre-summarization format

**Verdict:** ✅ PASS

### Issues
| # | Issue | Severity |
|---|---|---|
| 1 | Correctly identifies GMER 2023, published 2 June 2023 | ✅ Correct |
| 2 | Short form "GMER-23" confirmed | ✅ Correct |
| 3 | Curriculum principles (learner-centric, outcome-driven, horizontal/vertical integration) exact match to source | ✅ Correct |
| 4 | Pulls content from 6–7 external documents beyond GMER 2023 — scope creep | Low (acceptable under new criteria) |
| 5 | Mandatory departments list sourced from MSR 2020, not GMER 2023 | Low (not penalized under new criteria) |

---

## Query 6

**Query:** "What do I need to establish a medical college in India?"

**Reference Documents:** MARB Guidelines AY 2024-25, 246253.md (Establishment Regulations 2023)

**Chatbot Format:** V3.1 summarization format

**Verdict:** ⚠️ MOSTLY PASS — with format issue and unverified claims

### Format Compliance
| Element | Expected | Actual | Status |
|---|---|---|---|
| Overview | Concise summary paragraph | 3 bullet points | ❌ Non-compliant |
| Key Details | 2 sections × 4 sub-sections | 2 sections × 4 sub-sections | ✅ Compliant |

### Issues
| # | Issue | Severity |
|---|---|---|
| 1 | Eligible applicants (a–g) correctly stated per Section 6 of 246253.md | ✅ Correct |
| 2 | 420-bed (100 seats) and 605-bed (150 seats) hospital requirements confirmed | ✅ Correct |
| 3 | Population ratio 100 MBBS seats per 10 lakh — confirmed | ✅ Correct |
| 4 | **"Max two campuses, 30-minute travel time"** — not found in any ingested document | ⚠️ Hallucination risk |
| 5 | **"Land leased for minimum 30 years"** — not confirmed in 246253.md (only says "owned or arranged under lease") | ⚠️ Hallucination risk |
| 6 | **"220 beds minimum"** — not confirmed in corpus | ⚠️ Hallucination risk |
| 7 | Section 29 cited for MARB evaluation — should be Section 28(3) having regard to criteria in Section 29 | Medium |
| 8 | **Overview uses bullet points instead of summary paragraph** | ❌ Format non-compliant |

---

## Query 7

**Query:** "What is the detailed application process and timeline for obtaining MARB permission?"

**Reference Documents:** MARB Guidelines AY 2024-25, 246253.md, NMC Act

**Chatbot Format:** V3.1 summarization format

**Verdict:** ⚠️ MOSTLY PASS — with format issue and one unverified claim

### Format Compliance
| Element | Expected | Actual | Status |
|---|---|---|---|
| Overview | Concise summary paragraph | 3 bullet points | ❌ Non-compliant |
| Key Details | 2 sections × 4 sub-sections | 2 sections × 4 sub-sections | ✅ Compliant |

### Issues
| # | Issue | Severity |
|---|---|---|
| 1 | Section 28(3) correctly cited for final decision (corrected from Query 6) | ✅ Correct |
| 2 | Speaking orders under digital/e-signatures — confirmed in MARB Guidelines | ✅ Correct |
| 3 | SCN → compliance within 2 weeks; review within 7 working days — confirmed | ✅ Correct |
| 4 | AEBAS, HMIS, live video assessment methods — confirmed | ✅ Correct |
| 5 | **"LOI issued first, then LOP after bank guarantee"** — LOI step not found in MARB Guidelines AY 2024-25; document shows LOP/ROP/SCN issued within 1 working day of decision | ⚠️ Unverified |
| 6 | Specific AY 2024-25 dated milestones (15.09.2023, 28.02.2024 etc.) — not confirmed from MARB Guidelines; may be from a separate public notice not verified | ⚠️ Needs source confirmation |
| 7 | **Overview uses bullet points instead of summary paragraph** | ❌ Format non-compliant |

---

## Query 8

**Query:** "What qualifies as 'ragging' and what are the penalties?"

**Reference Document:** 231281.md — NMC (Prevention and Prohibition of Ragging in Medical Colleges and Institutions) Regulations, 2021

**Chatbot Format:** V3.1 summarization format

**Chatbot Response:**
> **1. Overview**
> - As per the National Medical Commission (Prevention and Prohibition of Ragging in Medical Colleges and Institutions) Regulations, 2021, ragging is strictly prohibited in all medical institutions, with stringent disciplinary actions mandated against perpetrators including suspension, expulsion, and legal proceedings.
> - Institutions must establish anti-ragging committees, squads, conduct awareness programs, and provide support systems including a 24×7 helpline and counselling services.
> - The NMC enforces a zero-tolerance policy with comprehensive penalties for both institutions and individuals involved in ragging incidents.
>
> **Sources:** Prevention and Prohibition of Ragging Regulations 2021 (Page 152), Public Notice Anti-Ragging Day (Page 1)
>
> **2. Key Details**
>
> **Definition and Institutional Obligations**
> - **Ragging definition:** The regulations define ragging comprehensively to include any act causing physical or psychological harm, creating fear, or violating the dignity of students.
> - **Mandatory institutional measures:** Medical institutions must establish Anti-Ragging Committees and Anti-Ragging Squads, conduct regular awareness programs, implement robust monitoring mechanisms.
> - **Preventive framework:** Institutions must promote a culture of inclusivity and respect, conduct thorough investigations of anonymous complaints including on-site enquiries.
> - **Compliance reporting:** Medical institutions must submit regular compliance reports to the NMC detailing preventive measures and outcomes.
>
> **Disciplinary Actions and Penalties**
> - **Individual penalties:** Students found guilty face suspension, expulsion, and legal proceedings under applicable laws.
> - **Institutional penalties:** Non-compliance attracts monetary penalties up to ₹1 crore per violation, reduction of student intake, stoppage of admissions, withholding of accreditation.
> - **General penalty provision:** Under the NMC Act, 2019, violations are punishable with imprisonment up to four years or fine up to ₹25,000 (individuals) or ₹1 lakh (companies), or both.
> - **Key regulatory actions:** NMC may impose warnings, withhold applications, reduce seats, stop admissions, or refer cases to the Ethics and Medical Registration Board.
>
> **Sources:** Prevention and Prohibition of Ragging Regulations 2021 (Page 152), NMC Press Release on Penalties (Page 1), General Penalty Provisions (Page 3), MSMER2023 Penalties (Page 7)

**Verdict:** ⚠️ PARTIAL PASS — one critical factual error

### Format Compliance
| Element | Expected | Actual | Status |
|---|---|---|---|
| Overview | Concise summary paragraph | 3 bullet points | ❌ Non-compliant |
| Key Details | 2 sections × 4 sub-sections | 2 sections × 4 sub-sections | ✅ Compliant |

### Issues
| # | Issue | Severity |
|---|---|---|
| 1 | Regulation name "NMC (Prevention and Prohibition of Ragging) Regulations, 2021" — confirmed correct per 231281.md | ✅ Correct |
| 2 | Individual penalties (suspension, expulsion, fine Rs. 25,000–1 lakh) — confirmed per Regulation 24(5) of 231281.md | ✅ Correct |
| 3 | Anti-Ragging Committee, Squad, helpline/control room — confirmed per Regulations 9, 10, 13 of 231281.md | ✅ Correct |
| 4 | **"Institutional penalties up to ₹1 crore per violation"** — confirmed correct per **MSMER 2023 (27_1.md, Section 8.1(b))**: "Monetary penalty not exceeding INR one crore per violation or act of omission by the medical institution." Note: this is distinct from the ragging-specific ₹1 lakh fine under Regulation 28(4)(a) of 231281.md. Both figures are valid under their respective regulations. | ✅ Correct (MSMER 2023 source) |
| 5 | General NMC Act penalty (4 years imprisonment / ₹25,000 / ₹1 lakh) applied to ragging context — not in 231281.md; sourced from a separate NMC Act general provision. Technically from a different regulatory framework | ⚠️ Context mismatch — minor |
| 6 | **Overview uses 3 bullet points instead of a concise summary paragraph** — violates V3.1 format spec | ❌ Format non-compliant |

---

## Query 9

**Query:** "How do I renew the Letter of Permission for MBBS admissions?"

**Reference Documents:** `50 UGMEB Public Notice dt 05-11-2024 (annual declaration).md`, `Pub Notice - UGMEB Ext - dtd 29-11-2024.md`, `document (76).md`, `public notice 5.md`

**Verdict:** ✅ PASS — format issue only

### Format Compliance
| Element | Expected | Actual | Status |
|---|---|---|---|
| Overview | Concise summary paragraph | 3 bullet points | ❌ Non-compliant |
| Key Details | 2 sections × 4 sub-sections | 2 sections × 4 sub-sections | ✅ Compliant |

### Issues
| # | Issue | Severity |
|---|---|---|
| 1 | Annual Declaration mandatory for LoP renewal; no seats permitted if missed — confirmed (Public Notice 05-11-2024, line 81) | ✅ Correct |
| 2 | Portal URL https://msmer.nmc.org.in — confirmed (Public Notice 05-11-2024, line 112) | ✅ Correct |
| 3 | AEBAS registration required; credentials shared with Nodal Officers — confirmed (Public Notice 05-11-2024, line 83) | ✅ Correct |
| 4 | Fee Rs. 3,54,000/- including 18% GST, online only — confirmed (Public Notice 05-11-2024, line 114) | ✅ Correct |
| 5 | Four mandatory AY 2025-26 upload items (i–iv) — all confirmed (Public Notice 05-11-2024, lines 87–95) | ✅ Correct |
| 6 | 75% faculty attendance mandatory; deficiency leads to renewal proposals not being considered — confirmed (document (76), lines 25, 48, 60) | ✅ Correct |
| 7 | Colleges granted LoP in 2024 with no students admitted for 2024-25 are exempt — confirmed (Pub Notice 29-11-2024, line 84) | ✅ Correct |
| 8 | Failure to deposit penalty → reduction of UG seats for subsequent year subject to appeal — confirmed (public notice 5, line 25) | ✅ Correct |
| 9 | **Overview uses 3 bullet points instead of a concise summary paragraph** — violates V3.1 format spec | ❌ Format non-compliant |

---

## Query 10

**Query:** "Rules for Indian students joining foreign medical courses?"

**Reference Documents:** `Advisoryalert.md`, `UGMEB Alert Note dt 21-07-2025.md`, `BoardPubNotice_FMG_merged.md`, `Public Notice dated 09.11.2023.md`, `APPROVED PUBLIC NOTICE -07.12.2023.md`, `Secy_corri_merged.md`, `20220729001210.md`

**Chatbot Format:** V3.1 summarization format

**Verdict:** ⚠️ MOSTLY PASS — one factual dating error + format issue

### Format Compliance
| Element | Expected | Actual | Status |
|---|---|---|---|
| Overview | Concise summary paragraph | 3 bullet points | ❌ Non-compliant |
| Key Details | 2 sections × 4 sub-sections | 2 sections × 4 sub-sections | ✅ Compliant |

### Issues
| # | Issue | Severity |
|---|---|---|
| 1 | FMGL Regulations 2021 notified 18.11.2021 — confirmed (Advisoryalert.md, UGMEB Alert Note 21-07-2025) | ✅ Correct |
| 2 | From 5 June 2019: NEET-UG qualification mandatory and treated as eligibility certificate — confirmed (Public Notice 09.11.2023, line 41) | ✅ Correct |
| 3 | Non-compliance → disqualification; sole responsibility on candidate — confirmed (Advisoryalert.md) | ✅ Correct |
| 4 | Course commensurate with GMER 1997 and subsequent amendments; subjects per Section 61(2) NMC Act — confirmed (BoardPubNotice_FMG_merged.md Page 3, Schedule-I of FMGL 2021) | ✅ Correct |
| 5 | Five critical compliance areas (duration, medium of instruction, syllabus, clinical training, internship/clerkship) — confirmed (Advisoryalert.md, UGMEB Alert Note 21-07-2025) | ✅ Correct |
| 6 | Indian Embassy in Mexico and MEA Eurasia Division concerns — confirmed (UGMEB Alert Note 21-07-2025) | ✅ Correct |
| 7 | Six institutional issues (i–vi: non-compliance, infrastructure, training quality, harassment, fees, refund denial) — exact match (UGMEB Alert Note 21-07-2025) | ✅ Correct |
| 8 | Pre-NEET exemption for AY 2018-19 and 2019-20; eligibility certificate required under Section 13(4B) IMC Act 1956 — confirmed (APPROVED PUBLIC NOTICE -07.12.2023.md Section 4) | ✅ Correct |
| 9 | BS Course students: governed by Screening Test Regulations 2002 + additional 1 year internship in India; one-time exemption — confirmed (Secy_corri_merged.md, Corrigendum 30.12.2025) | ✅ Correct |
| 10 | **"Corrigendum dated 16.12.2025"** — ❌ Wrong date. Actual corrigendum is dated **30.12.2025**. The 16.12.2025 is the NMC *meeting date* referenced inside the corrigendum body ("the National Medical Commission in its meeting dated 16.12.2025 has deliberated on the issue") — not the document date | Medium |
| 11 | COVID/Ukraine last-year students: completed studies/received certificate on or before 30 June 2022 → FMGE + 2 years CRMI — confirmed (20220729001210.md, Public Notice 28.07.2022, SC order in SLP No.2536-37/2022) | ✅ Correct |
| 12 | **Overview uses 3 bullet points instead of a concise summary paragraph** — violates V3.1 format spec | ❌ Format non-compliant |

---

## Query 11

**Query:** "Has NMC released any public notices regarding AEBAS?"

**Reference Documents:** `Pub Notice - AEBAS FACE - dated 16-04-2025.md`, `Public Notice dt 26-09-2025 reg AEBAS.md`, `document - 2024-01-25T132743.724.md`, `58 Letter dtd 06-03-2023.md`, `document-64.md`, `Public Notice for Advance declaration of holidays on AEBAS .md`, `Adivsory in connection to implementatin of AEBAS module.md`

**Chatbot Format:** V3.1 summarization format

**Verdict:** ✅ PASS — format issue only

### Format Compliance
| Element | Expected | Actual | Status |
|---|---|---|---|
| Overview | Concise summary paragraph | 3 bullet points | ❌ Non-compliant |
| Key Details | 2 sections × 4 sub-sections | 2 sections × 4 sub-sections | ✅ Compliant |

### Issues
| # | Issue | Severity |
|---|---|---|
| 1 | Multiple AEBAS public notices issued between 2022 and 2025 — confirmed (corpus contains notices from July 2022 onwards) | ✅ Correct |
| 2 | AEBAS mandated across all government and private medical colleges, linked to NMC Command-and-Control center — confirmed (Adivsory in connection to implementatin of AEBAS module.md, document (76).md) | ✅ Correct |
| 3 | Daily attendance of faculty, residents, supporting staff available on NMC portal and college websites as daily attendance dashboard — confirmed (document (76).md line 25, notice.md line 3271) | ✅ Correct |
| 4 | Shift to FACE-based Aadhaar authentication from 01 May 2025, leveraging UIDAI RD via NIC — confirmed (Pub Notice - AEBAS FACE - dated 16-04-2025.md) | ✅ Correct |
| 5 | GPS location (100-meter radius) to be shared with NMC by April 20, 2025 via support.aebas@nmc.org.in with Dean/Principal signature and stamp — confirmed exactly (Pub Notice - AEBAS FACE - dated 16-04-2025.md) | ✅ Correct |
| 6 | FACE Authentication App on Android Playstore and Apple Appstore; activated from April 24, 2025; difficulties to be reported before April 30, 2025 — confirmed (Pub Notice - AEBAS FACE - dated 16-04-2025.md) | ✅ Correct |
| 7 | AEBAS ID transfer to "Free Pool" if destination unknown, rather than blocking — confirmed (document - 2024-01-25T132743.724.md line 64) | ✅ Correct |
| 8 | Difficulties in ID transfer: approach NMC via it.nmc.org.in using AEBAS attendance ID transfer form — confirmed (document - 2024-01-25T132743.724.md line 66) | ✅ Correct |
| 9 | Faculty marking biometric attendance using fake fingerprints will face appropriate action; all must mark personally — confirmed (document-64.md, Public Notice 23.07.2024) | ✅ Correct |
| 10 | Advance declaration of gazetted holidays, local holidays, leaves in AEBAS module prior to calendar year/semester; 'add leave' and 'add tour' modules — confirmed (Public Notice for Advance declaration of holidays on AEBAS.md) | ✅ Correct |
| 11 | Non-compliance with AEBAS ID transfer → strict action including de-recognition and denial of UG/PG seat increases — confirmed (58 Letter dtd 06-03-2023.md, para 3) | ✅ Correct |
| 12 | **Overview uses 3 bullet points instead of a concise summary paragraph** — violates V3.1 format spec | ❌ Format non-compliant |

---

## Query 12

**Query:** "Are the Online applications for Establishment of New Medical Colleges intending to start Under Graduate (UG) course and for increase in the intake of UG seats in the established Medical Colleges w.r.t. AY 2026-27 now open?"

**Reference Documents:** `MARB_PublicNotice_OnlineApplications.md`, `Merged Extension UG Apply.md`, `AddendumBoard_merged.md`

**Chatbot Format:** Direct alert message (not V3.1 format)

**Verdict:** ⚠️ MOSTLY PASS — one factual error + format non-compliant

### Format Compliance
| Element | Expected | Actual | Status |
|---|---|---|---|
| Overview | Concise summary paragraph | N/A — direct alert-style response with no Overview / Key Details structure | ❌ Non-compliant |
| Key Details | 2 sections × 4 sub-sections | Not present | ❌ Non-compliant |

### Issues
| # | Issue | Severity |
|---|---|---|
| 1 | Deadline of 03.02.2026 at 12:00 midnight — confirmed exactly (Merged Extension UG Apply.md Page 2: "portal will remain active till 12.00 midnight on 03.02.2026") | ✅ Correct |
| 2 | **"Portal was active from 22.12.2025"** — ❌ Wrong. MARB_PublicNotice_OnlineApplications.md Page 2 states: "The online application portal shall be active from **29.12.2025** to 28.01.2026." The date 22.12.2025 is the Secretary's cover letter date, not the portal activation date | Medium |
| 3 | Extension granted until 03.02.2026, in continuation of notices dated 22.12.2025 and 07.01.2026 — confirmed (Merged Extension UG Apply.md Page 2) | ✅ Correct |
| 4 | "No further extensions were granted after 03.02.2026" — not confirmed from ingested corpus; no document evidencing extension beyond 03.02.2026 found, but absence cannot be guaranteed from corpus alone | ⚠️ Unverifiable claim |
| 5 | **Response not structured in V3.1 format** — no "1. Overview" paragraph or "2. Key Details" sections; delivered as a direct alert message | ❌ Format non-compliant |

---

## Query 13

**Query:** "What are the key requirements that a medical institution must fulfill before applying to increase the number of seats in an existing course, and which body must grant prior permission for such an increase?"

**Reference Documents:** `Public_Notice_26.03.2026-1.md`, `public notice pg.md`, `MARB Notice dtd 19-12-2024.md`, `FAQs on PGMER-2023.md`, `MAHARAJA LOP (1)_merged.md`

**Chatbot Format:** V3.1 summarization format

**Verdict:** ⚠️ MOSTLY PASS — one factual error + unconfirmed claim

### Format Compliance
| Element | Expected | Actual | Status |
|---|---|---|---|
| Overview | Concise summary paragraph | 3 bullet points | ❌ Non-compliant |
| Key Details | 2 sections × 4 sub-sections | 2 sections × 5 sub-sections (Requirements section has 5 bullets) | ⚠️ Minor deviation |

### Issues
| # | Issue | Severity |
|---|---|---|
| 1 | MARB as the statutory body under NMC responsible for assessing and rating medical institutions — confirmed | ✅ Correct |
| 2 | Applications submitted through NMC web portal during specified windows — confirmed | ✅ Correct |
| 3 | **"PGMSR-2023 (as amended through 20.02.2026)"** — ❌ Wrong amendment date. Public_Notice_26.03.2026-1.md (line 83) states: "PGMEB, NMC has notified amendments to PGMSR-2023 on **12.03.2026**." The date 20.02.2026 does not appear in any cited source | Medium |
| 4 | Deadline extended to 20.04.2026 — confirmed (Public_Notice_26.03.2026-1.md Page 2, line 85) | ✅ Correct |
| 5 | Valid Essentiality Certificate (EC) from State/UT Government, confirming desirability, feasibility, infrastructure, faculty, and clinical material — confirmed (public notice pg.md lines 288, 290) | ✅ Correct |
| 6 | Valid Consent of Affiliation (CoA) from affiliated university in prescribed proforma — confirmed (public notice pg.md, MARB Notice dtd 19-12-2024.md line 114) | ✅ Correct |
| 7 | Justification document for number of requested seats per prescribed annexure — confirmed (MARB Notice dtd 19-12-2024.md line 116; public notice pg.md) | ✅ Correct |
| 8 | **"Statutory Approvals from Pollution Control Board, Municipal Corporations/Councils"** — not confirmed in any of the cited sources; EC/CoA/Justification are the three mandated upload documents per `public notice pg.md`; statutory clearances may be referenced in Establishment Regulations (246253.md) but not verifiable from cited documents | ⚠️ Unconfirmed from cited sources |
| 9 | As per PGMER-2023, once permitted, course and seats automatically recognized; separate recognition not needed — confirmed exactly (FAQs on PGMER-2023.md line 112) | ✅ Correct |
| 10 | Annual Self-Declaration as per MSMER-2023 — confirmed (FAQs on PGMER-2023.md line 112) | ✅ Correct |
| 11 | False declarations or fabricated documents may result in permission revocation and non-recognition of degrees — confirmed (consistent with MARB Guidelines and MSMER 2023 enforcement provisions) | ✅ Correct |
| 12 | **Overview uses 3 bullet points instead of a concise summary paragraph** — violates V3.1 format spec | ❌ Format non-compliant |

---

## Query 14

**Query:** "What must a medical college obtain before it can open a new or higher course of study or increase its admission capacity, and to whom must the application be made?"

**Reference Documents:** `210357_NMC_Act.md`, `MARB Guidelines AY 2024-2025-1.md`, `PGMER 2023.md`, `Public_Notice_26.03.2026-1.md`, `246253.md`

**Chatbot Format:** V3.1 summarization format

**Verdict:** ✅ PASS — format issue only

### Format Compliance
| Element | Expected | Actual | Status |
|---|---|---|---|
| Overview | Concise summary paragraph | 3 bullet points | ❌ Non-compliant |
| Key Details | 2 sections × 4 sub-sections | 2 sections × 4 sub-sections | ✅ Compliant |

### Issues
| # | Issue | Severity |
|---|---|---|
| 1 | Prior permission from MARB required before establishing new college, starting PG course, or increasing seats — confirmed (NMC Act Section 28(1), line 559) | ✅ Correct |
| 2 | Application in prescribed form with particulars, fees, and supporting documents — confirmed (NMC Act Section 28(2), line 1097) | ✅ Correct |
| 3 | MARB evaluates within six months based on criteria in Section 29 of NMC Act 2019 — confirmed (NMC Act Section 28(3), line 565; Section 29, line 587) | ✅ Correct |
| 4 | For UG: CoA from recognized university, EC from State/UT, constitution documents, management composition, fees — confirmed (246253.md lines 569, 597) | ✅ Correct |
| 5 | Institutions can apply for PG courses one year after being permitted to start UG course (i.e. during second year of UG course) — confirmed exactly (PGMER 2023.md line 2136) | ✅ Correct |
| 6 | CoA valid at time of application; max validity 3 years; loses validity after application used (even if rejected); provisional CoA not accepted — confirmed (246253.md line 599) | ✅ Correct |
| 7 | No increase in seats without prior MARB permission; permission not granted if earlier sanctioned seats not admitted — confirmed exactly (246253.md line 655) | ✅ Correct |
| 8 | MARB evaluates based on Chapter II of Establishment of Medical Institutions, Assessment & Rating Regulations 2023 — consistent with NMC Act Section 29 criteria; 246253.md encodes these criteria | ✅ Correct |
| 9 | Physical inspection for private colleges applying for additional PG seats — confirmed (MARB Guidelines AY 2024-2025-1.md line 653) | ✅ Correct |
| 10 | Govt colleges (recognized for MBBS for 5 years) applying for additional PG seats exempted from physical inspection based on AEBAS data and objective parameters — confirmed exactly (MARB Guidelines AY 2024-2025-1.md line 653) | ✅ Correct |
| 11 | In case of deficiencies: sufficient time granted to report compliance, followed by surprise compliance verification inspection for new college / UG seat increase — confirmed exactly (MARB Guidelines AY 2024-2025-1.md line 657) | ✅ Correct |
| 12 | **Overview uses 3 bullet points instead of a concise summary paragraph** — violates V3.1 format spec | ❌ Format non-compliant |



---

## Summary Dashboard

| Query | Topic | Verdict | Critical Errors | Format Compliant |
|---|---|---|---|---|
| Q1 | Indian Medical Degrees Act 1916 | ❌ FAIL | Yes — repeal not mentioned | N/A (pre-format) |
| Q2 | MCI Elections | ⚠️ PARTIAL PASS | No | N/A (pre-format) |
| Q3 | Excess Admissions Procedures | ⚠️ MOSTLY PASS | No | N/A (pre-format) |
| Q4 | NMC Recognition Regulations | ✅ PASS | No | N/A (pre-format) |
| Q5 | GMER 2023 Curriculum | ✅ PASS | No | N/A (pre-format) |
| Q6 | Establishing a Medical College | ⚠️ MOSTLY PASS | Unverified figures | ❌ Overview = bullets |
| Q7 | MARB Application Process | ⚠️ MOSTLY PASS | LOI step unverified | ❌ Overview = bullets |
| Q8 | Ragging Definition & Penalties | ⚠️ PARTIAL PASS — format only | No critical factual errors | ❌ Overview = bullets |
| Q9 | LoP Renewal for MBBS | ✅ PASS | No critical errors | ❌ Overview = bullets |
| Q10 | Foreign Medical Course Rules | ⚠️ MOSTLY PASS | Corrigendum date wrong (16.12.2025 vs 30.12.2025) | ❌ Overview = bullets |
| Q11 | AEBAS Public Notices | ✅ PASS | No critical errors | ❌ Overview = bullets |
| Q12 | UG Application Portal AY 2026-27 Status | ⚠️ MOSTLY PASS | Portal start date wrong (22.12.2025 stated vs 29.12.2025 actual) | ❌ Not V3.1 format |
| Q13 | Requirements for Seat Increase — MARB | ⚠️ MOSTLY PASS | PGMSR amendment date wrong (20.02.2026 stated vs 12.03.2026 actual) | ❌ Overview = bullets |
| Q14 | Prior Permission for New Course / Seat Increase | ✅ PASS | No critical errors | ❌ Overview = bullets |

---

## Recurring Issues (Cross-Query)

| Issue | Queries Affected | Priority |
|---|---|---|
| **Overview section uses bullet points** instead of a concise summary paragraph — violates V3.1 format spec | Q6, Q7, Q8, Q9, Q10, Q11, Q13, Q14 | High — fix immediately |
| **Response not in V3.1 format** (no Overview / Key Details structure) — delivered as direct alert message | Q12 | High — format non-compliant |
| **PGMSR-2023 amendment date** stated as 20.02.2026 — actual date is 12.03.2026 per Public_Notice_26.03.2026-1.md | Q13 | Medium |
| **Unverified figures** (30-min campus rule, 30-year lease, 220-bed minimum) — not confirmed in any ingested document | Q6 | High |
| **LOI before LOP sequence** not confirmed in MARB Guidelines AY 2024-25; document shows LOP/ROP/SCN issued within 1 working day of decision | Q7 | Medium |