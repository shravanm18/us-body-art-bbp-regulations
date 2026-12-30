# U.S. Body Art Bloodborne Pathogens & Licensing Regulations (50 States + DC, 2026)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25781353.svg)](https://doi.org/10.5281/zenodo.25781353)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Jurisdictions](https://img.shields.io/badge/Jurisdictions-50%20States%20%2B%20DC-2A6F68.svg)](./data/us_body_art_bbp_regulations_2026.csv)
[![Verified](https://img.shields.io/badge/Data%20Verified-2026--12--30-57534E.svg)](#methodology)

An open, CC BY 4.0 dataset compiling public statutory and health-department rules for **tattoo, body piercing, and permanent makeup (PMU / microblading)** bloodborne pathogens training (`OSHA 29 CFR 1910.1030`) and licensing structures across **all 50 U.S. states and the District of Columbia**, paired with primary `.gov` source URLs.

- **Companion Interactive Lookup:** [Body Art Legality & Requirements Checker](https://101cert.com/tools/body-art-legality-checker)
- **Open-State Regulatory Summaries:** [State Body Art BBP Guides](https://101cert.com/states)
- **Raw Data Files:** [`data/us_body_art_bbp_regulations_2026.csv`](./data/us_body_art_bbp_regulations_2026.csv) · [`data/us_body_art_bbp_regulations_2026.json`](./data/us_body_art_bbp_regulations_2026.json) · [`data/summary_stats.json`](./data/summary_stats.json)

---

## Key Findings (as of December 30, 2026)

- **Open OSHA 29 CFR 1910.1030 Statewide (No Closed Vendor List):** **9 of 51 (17.6%)** — `IL, IN, KY, MN, MO, NC, TX, UT, WA`.
  - *Notable hour rule:* Minnesota (`MN`) mandates **5 hours** of BBP coursework covering prevention of disease transmission, infection control, and aseptic technique (`Minn. Stat. § 146B.03`).
- **Open OSHA in Select Counties Only:** **3 of 51 (5.9%)** — `AZ, CO, NV`.
  - `AZ`: open across Maricopa (Phoenix), Pima (Tucson), Pinal, Yavapai, and Mohave counties; Coconino County (Flagstaff) requires County approval.
  - `CO`: El Paso County (Colorado Springs) accepts OSHA-compliant BBP training; other CO counties maintain separate local rules.
  - `NV`: Clark County (Las Vegas / SNHD) and Washoe County (Reno / NNPH) accept OSHA-compliant BBP training; rural counties and Carson City require health-authority approval (`NAC 444.00821`).
- **Pre-Approved Vendor Lists, Local Approval, or Separate Verification:** **39 of 51 (76.5%)** — includes California (`Cal. HSC § 119307`, 2+ hour LEA-approved BBP), Florida, Iowa, New York, New Jersey, Oklahoma, Oregon, and 32 other jurisdictions.
- **Primary Licensing Models Across 51 Jurisdictions:**
  - **Artist + Studio License:** **24 (47.1%)**
  - **Local Artist + Studio Permit:** **11 (21.6%)**
  - **Local Health Permits:** **9 (17.6%)**
  - **Studio License (State Only):** **7 (13.7%)**

---

## Charts (CC BY 4.0)

![U.S. Body Art Bloodborne Pathogens Provider Rules (50 States + DC, 2026)](./charts/us_body_art_bbp_provider_rules_2026.png)

![How U.S. States & DC License Body Art Practitioners and Studios (2026)](./charts/us_body_art_licensing_models_2026.png)

All charts are reproducible via [`scripts/generate_charts.py`](./scripts/generate_charts.py). Primary charts in `charts/` include the 101Cert mark for web and press reuse; clean, logo-free editions for Wikipedia and Wikimedia Commons reuse live in [`charts/wikimedia/`](./charts/wikimedia/) ([`us_body_art_bbp_provider_rules_2026.png`](./charts/wikimedia/us_body_art_bbp_provider_rules_2026.png) · [`us_body_art_licensing_models_2026.png`](./charts/wikimedia/us_body_art_licensing_models_2026.png)).

---

## Full 51-Jurisdiction Reference Table

| State | Code | Licensing Model | BBP Provider Rule | Hours | Statute | Official `.gov` Source |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| Alabama | `AL` | Local Artist + Studio Permit | Pre-approved / local approval | ADPH-Approved BBP | Ala. Admin. Code Ch. 420-3-23 | [Agency portal](https://www.alabamapublichealth.gov/foodsafety/body-art.html) |
| Alaska | `AK` | Artist + Studio License | Pre-approved / local approval | Board-Listed BBP | AS 08.13 & 12 AAC 09 | [Agency portal](https://www.commerce.alaska.gov/web/cbpl/ProfessionalLicensing/BoardofBarbersHairdressers) |
| Arizona | `AZ` | Local Health Permits | Open OSHA (select counties) | 1-Hr OSHA 1910.1030 | A.R.S. § 13-3721 & OSHA 29 CFR 1910.1030 | [Agency portal](https://directorsblog.health.azdhs.gov/tattoo-you/) |
| Arkansas | `AR` | Artist + Studio License | Pre-approved / local approval | ADH-Approved BBP | Ark. Code § 17-26-606 & 17 CAR pt. 54 | [Agency portal](https://healthy.arkansas.gov/programs-services/licensing-military-member-licensure-permits-plan-reviews/cosmetology/tattoo-and-body-art-faqs/) |
| California | `CA` | Local Artist + Studio Permit | Pre-approved / local approval | 2+ Hr CA LEA Approved | Cal. HSC §§ 119300–119328 & 8 CCR § 5193 | [Agency portal](https://www.cdph.ca.gov/Programs/CEH/DRSEM/Pages/EMB/BodyArt/Body-Art.aspx) |
| Colorado | `CO` | Local Health Permits | Open OSHA (select counties) | 1-Hr OSHA (El Paso) / County Rules | 6 CCR 1010-22 & Local County Regs | [Agency portal](https://www.elpasocountyhealth.org/licenses-permits-inspections-water-testing/body-art/) |
| Connecticut | `CT` | Artist + Studio License | Pre-approved / local approval | DPH-Approved BBP | Conn. Gen. Stat. Ch. 387a (§ 20-266o) | [Agency portal](https://portal.ct.gov/dph/practitioner-licensing--investigations/tattoo/tattoo-technician) |
| Delaware | `DE` | Studio License (State) | Pre-approved / local approval | DE DPH-Approved BBP | 16 Del. Admin. Code 4451 | [Agency portal](https://firststeps.delaware.gov/body_art/) |
| District of Columbia | `DC` | Artist + Studio License | Pre-approved / local approval | DC Board-Approved Biohazard | 25-G DCMR § 200.4(c) | [Agency portal](https://dchealth.dc.gov/publication/body-art-regulations) |
| Florida | `FL` | Artist + Studio License | Pre-approved / local approval | 3-Hr FL 64E-28 Approved | Fla. Stat. §§ 381.00771–381.00791 & 64E-28 F.A.C. | [Agency portal](https://www.floridahealth.gov/licensing-regulations/regulated-professions/tattooing/tattoo-establishment-licensure-requirements/) |
| Georgia | `GA` | Local Artist + Studio Permit | Pre-approved / local approval | GA-Approved BBP + Exam | Ga. Comp. R. & Regs. R. 511-3-8-.07 | [Agency portal](https://dph.georgia.gov/environmental-health/body-art) |
| Hawaii | `HI` | Artist + Studio License | Pre-approved / local approval | HI-Contracted BBP Exam | HRS § 321-375 & HAR Ch. 11-17 | [Agency portal](https://health.hawaii.gov/san/files/2018/06/instructions-to-obtain-tattoo-artist-license.pdf) |
| Idaho | `ID` | Local Health Permits | Pre-approved / local approval | Local / OSHA 1910.1030 | Idaho Code § 18-1523 | [Agency portal](https://legislature.idaho.gov/statutesrules/idstat/title18/t18ch15/sect18-1523/) |
| Illinois | `IL` | Studio License (State) | Open OSHA (statewide) | 1-Hr OSHA 1910.1030 | 410 ILCS 54 & 77 Ill. Adm. Code Part 797 | [Agency portal](https://www.ilga.gov/ftp/JCAR/AdminCode/077/077007970013000R.html) |
| Indiana | `IN` | Local Artist + Studio Permit | Open OSHA (statewide) | 1-Hr OSHA 1910.1030 | IC 16-19-3-4.1 & 410 IAC 1-5 | [Agency portal](https://www.in.gov/health/eph/tattoo-and-body-piercings/tattoo-and-body-piercings-section-b/) |
| Iowa | `IA` | Artist + Studio License | Pre-approved / local approval | DIAL-Approved BBP | Iowa Code § 135.37 & 641 IAC Ch. 22 | [Agency portal](https://dial.iowa.gov/licenses/tattoo/tattoo-artist-permits) |
| Kansas | `KS` | Artist + Studio License | Pre-approved / local approval | KBOC-Approved Infection Control | K.S.A. 65-1940 et seq. & K.A.R. 69-15-12 | [Agency portal](https://www.ks.gov/kboc/professions/body-art/) |
| Kentucky | `KY` | Local Artist + Studio Permit | Open OSHA (statewide) | 1-Hr OSHA 1910.1030 | KRS 211.760, 902 KAR 45:065 & 45:070 | [Agency portal](https://www.chfs.ky.gov/agencies/dph/dphps/psb/Documents/Bloodborne-Fact-Sheet.pdf) |
| Louisiana | `LA` | Artist + Studio License | Pre-approved / local approval | LDH-Registered BBP | La. R.S. 40:2833 & LAC Title 51, Part XXVIII | [Agency portal](https://ldh.la.gov/page/commercial-body-art) |
| Maine | `ME` | Artist + Studio License | Pre-approved / local approval | Maine DHHS-Approved BBP | 32 M.R.S. Ch. 63 & 10-144 CMR Ch. 209–210 | [Agency portal](https://www.maine.gov/dhhs/mecdc/services/business-services/business-licensing/renew-your-license) |
| Maryland | `MD` | Local Health Permits | Pre-approved / local approval | County / OSHA 1910.1030 | COMAR 10.06.01.06 & County Ordinances | [Agency portal](https://health.maryland.gov/phpa/OEHFP/EH/pages/tattooing.aspx) |
| Massachusetts | `MA` | Local Artist + Studio Permit | Pre-approved / local approval | Board-Approved BBP | M.G.L. c. 111 & MDPH Model Body Art Regs | [Agency portal](https://www.mass.gov/lists/body-art) |
| Michigan | `MI` | Studio License (State) | Pre-approved / local approval | OSHA / County Approved | Mich. PA 375 (MCL 333.13101–13112) | [Agency portal](https://www.michigan.gov/mdhhs/doing-business/licensing/body-art) |
| Minnesota | `MN` | Artist + Studio License | Open OSHA (statewide) | 5-Hr MDH Ch. 146B | Minn. Stat. Ch. 146B (§§ 146B.03, 146B.07) | [Agency portal](https://www.revisor.mn.gov/statutes/cite/146B.03) |
| Mississippi | `MS` | Artist + Studio License | Pre-approved / local approval | MSDH-Approved / Red Cross | Miss. Code § 73-61-1 et seq. | [Agency portal](https://msdh.ms.gov/resources/public-health-forms/license-application-forms/by-profession) |
| Missouri | `MO` | Artist + Studio License | Open OSHA (statewide) | 1-Hr / 2-Hr MO 5-Topic BBP | RSMo § 324.522 & 20 CSR 2267-2.010 | [Agency portal](https://www.sos.mo.gov/cmsimages/adrules/csr/current/20csr/20c2267-2.pdf) |
| Montana | `MT` | Studio License (State) | Pre-approved / local approval | DPHHS-Approved BBP | Title 50, Ch. 48 MCA & ARM 37.112.147 | [Agency portal](https://dphhs.mt.gov/publichealth/EHFS/BodyArt/BodyArt) |
| Nebraska | `NE` | Artist + Studio License | Pre-approved / local approval | 2-Hr NE Accredited BBP | 172 NAC 44 | [Agency portal](https://dhhs.ne.gov/licensure/Pages/Body-Art-Profession.aspx) |
| Nevada | `NV` | Local Health Permits | Open OSHA (select counties) | 1-Hr OSHA 1910.1030 (Clark SNHD & Washoe NNPH) | SNHD Regs §§ 5.3.1 & 8.3.1 · NNPH IBD § 030.006 · NAC 444.00821 | [Agency portal](https://www.nnph.org/programs-and-services/environmental-health/tattoo-program.php) |
| New Hampshire | `NH` | Artist + Studio License | Pre-approved / local approval | 3-Hr NH Plc 600 Approved | N.H. RSA 314-A & Plc 600 | [Agency portal](https://www.oplc.nh.gov/find-board/body-art-practitioners) |
| New Jersey | `NJ` | Local Artist + Studio Permit | Pre-approved / local approval | NJDOH-Recognized BBP | N.J.A.C. 8:27 (State Sanitary Code Ch. VIII) | [Agency portal](https://www.nj.gov/health/ceohs/phfpp/body_art) |
| New Mexico | `NM` | Artist + Studio License | Pre-approved / local approval | NM Board-Approved BBP | NMSA § 61-17B & 16.36.2 NMAC | [Agency portal](https://www.rld.nm.gov/boards-and-commissions/individual-boards-and-commissions/body-art-practitioners/) |
| New York | `NY` | Local Health Permits | Pre-approved / local approval | 3-Hr NYC Health Academy / County Rules | NYC Health Code Art. 181 & Local NYS County Regs | [Agency portal](https://www.nyc.gov/site/doh/business/health-academy/infection-control-training-for-tattoo-artists.page) |
| North Carolina | `NC` | Local Artist + Studio Permit | Open OSHA (statewide) | 1-Hr OSHA 1910.1030 | N.C. Gen. Stat. § 130A-283 & 15A NCAC 18A .3200 | [Agency portal](https://ehs.dph.ncdhhs.gov/faf/pti/tattoos.htm) |
| North Dakota | `ND` | Local Artist + Studio Permit | Pre-approved / local approval | Local Health Unit BBP | NDCC § 23-01-35 & NDAC Ch. 33-41-01 | [Agency portal](https://www.hhs.nd.gov/health/food-and-lodging/tattoo) |
| Ohio | `OH` | Studio License (State) | Pre-approved / local approval | Local Board Accepted BBP + First Aid | Ohio Admin. Code 3701-9-04 | [Agency portal](https://codes.ohio.gov/ohio-administrative-code/rule-3701-9-04) |
| Oklahoma | `OK` | Artist + Studio License | Pre-approved / local approval | Accredited BBP + Exam | 21 O.S. § 842.1 & OAC 310:233 | [Agency portal](https://oklahoma.gov/health/services/licensing-inspections/consumer-health-service/licensure/body-piercing-and-tattoo.html) |
| Oregon | `OR` | Artist + Studio License | Pre-approved / local approval | HLO-Approved Training & CE | ORS 690.350–690.415 & OAR 331-900 to 925 | [Agency portal](https://www.oregon.gov/oha/ph/hlo/pages/index.aspx) |
| Pennsylvania | `PA` | Local Health Permits | Pre-approved / local approval | Phila DPH Closed List / Local OSHA | Local Health Codes (e.g. Philadelphia Health Code) | [Agency portal](https://www.phila.gov/documents/body-artist-certificate-applications/) |
| Rhode Island | `RI` | Artist + Studio License | Pre-approved / local approval | RIDOH Registration Exam | 216-RICR-40-10-15 & 40-10-16 | [Agency portal](https://health.ri.gov/licensing/tattooing-body-piercing) |
| South Carolina | `SC` | Studio License (State) | Pre-approved / local approval | SC DPH Closed BBP List | S.C. Code § 44-34-10 et seq. & Reg. 60-111 | [Agency portal](https://dph.sc.gov/professionals/healthcare-quality/licensed-facilities-professionals/tattoo-facilities) |
| South Dakota | `SD` | Local Health Permits | Pre-approved / local approval | Municipal / OSHA 1910.1030 | SDCL 9-34-17 & ARSD 44:12 | [Agency portal](https://sdlegislature.gov/Rules/Administrative/44:12) |
| Tennessee | `TN` | Artist + Studio License | Pre-approved / local approval | TN Closed List (Knox / Shelby / APT) | T.C.A. § 62-38 & Rule 1200-23-3 | [Agency portal](https://www.tn.gov/health/eh.html) |
| Texas | `TX` | Studio License (State) | Open OSHA (statewide) | 1-Hr OSHA 1910.1030 | Tex. HSC Ch. 146 & 25 TAC §§ 229.401–413 | [Agency portal](https://www.dshs.texas.gov/tattoo-body-piercing-studios/frequently-asked-questions-about-getting-a-tattoo-or-body-piercing) |
| Utah | `UT` | Local Artist + Studio Permit | Open OSHA (statewide) | 1-Hr OSHA 1910.1030 (2024) | Utah Admin. Code R392-701-12(1) | [Agency portal](https://adminrules.utah.gov/Rule/2925) |
| Vermont | `VT` | Artist + Studio License | Pre-approved / local approval | 3-Hr VT OPR Rule 2.2 | 26 V.S.A. Ch. 79 (§ 4105) & Rule 2.2 | [Agency portal](https://sos.vermont.gov/tattooists-body-piercers/forms-instructions) |
| Virginia | `VA` | Artist + Studio License | Pre-approved / local approval | 5-Hr VA Board Approved | Va. Code § 54.1-700 & 18VAC41-50 | [Agency portal](https://www.dpor.virginia.gov/Boards/BarberCosmo) |
| Washington | `WA` | Artist + Studio License | Open OSHA (statewide) | 1-Hr OSHA 1910.1030 | RCW 18.300 & WAC 308-22-040(2) | [Agency portal](https://dol.wa.gov/professional-licenses/tattoos-body-piercing-body-art-and-permanent-cosmetics/get-your-license-tattoos-body-piercing-body-art-and-permanent-cosmetics) |
| West Virginia | `WV` | Local Artist + Studio Permit | Pre-approved / local approval | WV OEHS-Recognized BBP | W. Va. Code Ch. 16 Art. 38 & 64 CSR 80 | [Agency portal](https://oehs.wvdhhr.org/phs/infectious-medical-waste-disease-control/body-piercing-studio-information/) |
| Wisconsin | `WI` | Artist + Studio License | Pre-approved / local approval | DSPS-Approved BBP + STD | Wis. Stat. § 463.10 & Wis. Admin. Code Ch. SPS 221 | [Agency portal](https://dsps.wi.gov/a-z-professions-list/body-piercer/) |
| Wyoming | `WY` | Local Health Permits | Pre-approved / local approval | County Exam / Recognized Org | Local County Body Art Regs (e.g. CLCPH Sec. 5) | [Agency portal](https://clcpublichealth.org/environmental-health-home/body-art/) |

---

## Dataset Schema (`data/us_body_art_bbp_regulations_2026.csv`)

| Column | Description |
| :--- | :--- |
| `state_code` | Two-letter USPS state/territory code (`AL`–`WY`, `DC`). |
| `state_name` | Jurisdiction name. |
| `licensing_model` | Normalized regulatory model (`ARTIST_AND_STUDIO`, `ARTIST_PERMIT_LOCAL`, `LOCAL_COUNTY_OR_CITY`, `STUDIO_ONLY_STATE`). |
| `licensing_model_label` | Human-readable licensing model label. |
| `regulatory_agency` | Primary state or county enforcement agency. |
| `statute_citation` | Governing statute, administrative code, or health regulation citation. |
| `bbp_provider_category` | `open_osha_statewide`, `open_osha_select_counties`, or `preapproved_or_local_approval`. |
| `bbp_hours_summary` | Reported BBP training duration or approval rule summary. |
| `renewal_cycle` | Typical artist/studio permit or BBP renewal cycle. |
| `local_overrides_note` | County or municipal exceptions that diverge from state-level rules. |
| `official_gov_url` | Primary official `.gov` or statutory health-district source URL. |
| `data_verified_date` | ISO-8601 date of last public-record verification (`2026-12-30`). |

---

## Methodology

Every row is compiled strictly from publicly accessible state statutes, administrative codes, and official `.gov` / statutory health-district pages. No private correspondence, personal contact information, or non-public records are included. Where a state delegates body art permitting to counties or cities, local overrides are noted in `local_overrides_note`.

This dataset is provided for informational and research purposes only and does **not** constitute legal advice. Practitioners and studio operators should verify current requirements with their local health department before applying for a license or permit.

*(Note: OSHA does not approve, endorse, or accredit online bloodborne pathogens courses. Federal `29 CFR 1910.1030` establishes training topic and employer exposure-control-plan obligations.)*

---

## License & Citation

This repository is licensed under **Creative Commons Attribution 4.0 International (CC BY 4.0)** — see [`LICENSE`](./LICENSE). Metadata for scholarly archiving is provided in [`CITATION.cff`](./CITATION.cff).

```text
101Cert Compliance Research Team (2026).
U.S. Body Art Bloodborne Pathogens & Licensing Regulations (50 States + DC, 2026) [Dataset].
Version 2026.12.30.1. Zenodo. https://doi.org/10.5281/zenodo.25781353
Concept DOI (all versions): https://doi.org/10.5281/zenodo.25781352
GitHub: https://github.com/shravanm18/us-body-art-bbp-regulations
Companion interactive checker: https://101cert.com/tools/body-art-legality-checker
License: CC BY 4.0.
```

See [`WIKIMEDIA_COMMONS_UPLOAD_GUIDE.md`](./WIKIMEDIA_COMMONS_UPLOAD_GUIDE.md) for the ready-to-paste Wikimedia Commons upload instructions.
