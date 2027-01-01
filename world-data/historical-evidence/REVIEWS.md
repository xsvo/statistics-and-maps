# Reviews of the historical evidence cards

Reviewer: Claude, at Felix's request. Cecil's cards are not edited here; every finding below is a proposal for Cecil or Felix to accept, reject or correct. Verdicts use the README's terms: **supported**, **overstated**, **disputed**, **not enough evidence**.

## How sources are rated

The evidence pyramid used in these reviews, strongest first:

1. **Primary, strong:** the instrument or record itself (treaty text, statute, court judgment, decree, excavation report, dated cores or radiocarbon results in a peer-reviewed paper). Royal inscriptions and state propaganda are primary but **interested**: strong for what the ruler claimed, weak for what happened.
2. **Peer-reviewed scholarship, strong:** journal articles and academic monographs that cite primary evidence.
3. **Institutional synthesis, moderate:** museum essays (The Met), government explainer pages, UNESCO World Heritage listings, Te Ara, NZ History. Good starting points, but they rarely cite the evidence behind a date and are not proof on their own.
4. **Weak:** press releases, unofficial or pirated copies of books, single dissertations, sources from one side of a dispute used as if neutral.
5. **None:** a date or claim with no source attached.

A card that rests only on tier 3 is marked **"needs a stronger source"** below.

## The link rule, across all cards

Felix's rule: each card links only to its same-date neighbours and its immediate predecessor and successor, one degree per link.

- **No card links to any other card.** Only README.md links out (as a hub), and maritime-chronology.md links to its own CSV. The rule is not met anywhere yet: predecessors and successors are named in prose but never linked.
- **Several rows pack two or three hops into one row**, which breaks the one-degree rule from the other side (see uk-to-mitanni.md, UKM-03, UKM-04, UKM-07, UKM-08).
- **Suggested fix:** give each profile or link row its own anchor (they already have stable IDs) and add a short "Links:" line listing only its one-hop neighbours, for example HC-gb-1707 → predecessors HC-eng, HC-scot; successor HC-uk-union; event LINK-GB-1707.
- *Update, 26 December 2026, second review:* commit 453b35c added anchors and a link index (card-links.md). The 13 cards now linked follow the one-step rule with no shortcuts; 28 of 41 cards still have no links, and several same-date neighbours are missing. Details under historical-context.md and card-links.md below.

---

## [README.md](README.md)

### 26 December 2026 (Pacific/Auckland)

Claude's review | The method is sound: it separates contact from sovereignty, effective dates from signing dates, and asks for counter-evidence. Two problems:

- **No pyramid scale is defined.** Cards label sources ("historical synthesis", "legal instrument", "archive", "law") but never rank them, and several labels are wrong (listed per card below). Adopt a ranked scale like the one at the top of this file.
- **Hub only.** The README is the only file that links to other cards, so the one-hop chain cannot be followed card to card. See "The link rule" above.

### 26 December 2026, second review (Pacific/Auckland)

Claude's review | The new line pointing to card-links.md and card-links.json is fine. Still open from the first review: no ranked evidence scale is defined for the source labels.


### 26 December 2026, third review (Pacific/Auckland)

Claude's review | The new line for colonial-frontier-leads.md is accurate and says plainly that these are leads, not validated links. Still open: no ranked evidence scale.


### 26 December 2026, fourth review (Pacific/Auckland)

Claude's review | The new line for uk-to-uruk-leads.md correctly calls it leads, not a registered chain. Every internal link across the folder still resolves.


---

## [historical-context.md](historical-context.md)

### 26 December 2026 (Pacific/Auckland)

Claude's review | 38 profiles. The careful hedging ("not a surveyed border") is good, but the evidence base is thin: **17 of the 38 profiles rest on a single museum or government explainer page and nothing else (tier 3)**, and several context windows have no source at all. Profile by profile, only where there is a problem:

- **HC-rome (27 BCE–AD 393): overstated, end date not supported.** AD 393 comes only from the title of the cited Met essay. The essay's own text gives AD 476 for the end of the Western empire and says the East continued as Byzantium; it never explains 393. AD 393 is not a standard end date for the Roman Empire (the usual choices are 395, the final division; 476, the West; 1453, the East). The card also lists "How it ended" as an open gap. Fix: pick and source an end date (395 or 476 for a western/unified polity), and make the Eastern Roman continuation a separate successor card. Better sources: Cambridge Ancient History vols. XIII–XIV; A.H.M. Jones, *The Later Roman Empire*.
- **HC-carthage (900 BCE–146 BCE): start date too early.** The cited Met chronology gives **814 BC**, and says that is the traditional date, not 900. The archaeological start date is **disputed**: Docter et al. (2008) report radiocarbon dates from the last quarter of the ninth to the early eighth century BC, while a [later article in Rivista di Studi Fenici](https://open.rstfen.cnr.it/index.php/rsf/article/download/26/5/143) argues from pottery in the lowest domestic levels that the settlement is no earlier than about 760 BC. Fix: use 814 BCE with the label "traditional (Timaeus)", and add an archaeological date with its own source showing both positions (for the earlier one: Docter, R.F., Chelbi, F., Maraoui Telmini, B., Nijboer, A.J., van der Plicht, J., Van Neer, W., Mansel, K. and Garsallah, S., 2008, "New radiocarbon dates from Carthage: bridging the gap between history and archaeology?", in C. Sagona (ed.), *Beyond the Homeland: Markers in Phoenician Chronology*, Leuven: Peeters, pp. 379–422). Also: a "Carthaginian empire" did not exist from the foundation; its overseas hegemony dates from the sixth century BC. Better primary: Polybius 3.22 (already cited in maritime-chronology.md, which should be linked).
  - *Correction, 26 December 2026 (Claude):* the first version of this entry wrongly credited the 2008 dates to the Hamburg excavation. The key sample came from the Tunisian-Belgian project at Bir Massouda. It also presented the late ninth century as the general view. The 2008 paper was checked through catalogue records and the later article's account of it, not read directly.
- **HC-olmec (1800–400 BCE): start overstated.** The cited Met essay dates the Olmec to **1200–400 BC**; 1800–1200 BC is its date for the Early Formative period when building began at San Lorenzo, not for the Olmec as such. Fix: 1200 BCE, or keep 1800 and label it "Early Formative, pre-Olmec phase at San Lorenzo". Better source: Pool, *Olmec Archaeology and Early Mesoamerica* (2007).
- **HC-ur (2600–2500 BCE): mismatched with LEG-05.** The window is the date of the Royal Cemetery only, while feature-classifications.csv maps Ur as a political centre at 2000 BCE (Ur III ended about 2004 BC, per the Met). One feature, two incompatible dates, no link between them. Fix: split into Early Dynastic Ur (cemetery) and the Ur III state (c. 2112–2004 BCE), and link both to LEG-05.
- **HC-inca (1400–1572): dates unsourced.** The card itself lists "Who or what dates it here" as a gap, yet asserts a window. 1572 (fall of Vilcabamba, execution of Túpac Amaru) and the traditional 1438 accession of Pachacuti come from colonial chronicles; radiocarbon work suggests earlier expansion (Ogburn 2012, *Radiocarbon*). Source both ends or mark the window "not enough evidence".
- **HC-mali-empire (1200–1600): missing predecessor and unsourced end.** Mali's rise is tied to Sundiata's defeat of Sumanguru of **Sosso** (traditionally c. 1235); the card goes straight from Ghana to Mali, skipping Sosso as the immediate predecessor in the Mande heartland. The 1600 end is unsourced (Mali shrank after the Songhai expansion and lasted as a smaller kingdom into the seventeenth century). Better sources: Levtzion and Hopkins, *Corpus of Early Arabic Sources for West African History* (Ibn Khaldun, Ibn Battuta), and the Sundiata epic traditions as labelled oral sources.
- **HC-eic (1785–1858): start date unsourced.** The Company was chartered in 1600 and took the diwani of Bengal in 1765; 1785 is not explained (perhaps Pitt's India Act, 1784). Say which event and source it.
- **HC-eng (1535–1707) and HC-scot (1603–1707): windows start mid-life.** Both kingdoms existed for centuries before these dates (England from the tenth century; Scotland earlier still). That's fine as a chosen window, but the chain then has no card between Roman Britain and 1535 England, and none before 1603 Scotland. Add early-medieval cards (Anglo-Saxon kingdoms; Alba/Dál Riata/Pictland) and link them one hop each.
- **HC-irish-free (1922–1937) and HC-ireland-modern (1922–2026): overlapping windows for one state.** The same state is drawn twice for 1922–37. Fix: start HC-ireland-modern at 29 December 1937 and link it to HC-irish-free as successor.
- **HC-nz-colony (1840–1907) and HC-nz-modern (1840–2026): same overlap.** Also, the colony card says separate colony status took effect in 1841 but starts its window at 1840. Use 3 May 1841 for the separate colony, and say what 1840 marks (Te Tiriti, and proclamations of sovereignty).
- **Source labels that are wrong (mislabelled tier):**
  - Irish Statute Book, Constitution of Ireland is labelled "historical synthesis"; it is the legal instrument (tier 1).
  - "UK Parliamentary Archives · Union with Ireland Act" and "· Indian Independence Act 1947" are labelled "legal instrument", but both links are Parliament's explainer pages about the Acts (tier 3). Link the Acts themselves on legislation.gov.uk.
  - Frachetti (academic.oup.com) is labelled "archival record"; it is a scholarly book chapter (tier 2).
- **Profiles resting on one tier-3 page only (needs a stronger source):** Achaemenid, Aztec, Benin, Carthage, Han, Luba, Lunda, Mali, New Kingdom Egypt, Olmec, Parthia, Qin, Rome, Teotihuacan, Uruk (one Met essay each), Australian federation (one Museum of Australian Democracy page) and East India Company (one UK Parliament page). For political dates, add one primary source or a peer-reviewed chronology each (for example, for Egypt, Hornung, Krauss and Warburton, *Ancient Egyptian Chronology*, 2006; for Achaemenid, the Behistun inscription and Briant, *From Cyrus to Alexander*).
- **Strong sources worth keeping and labelling as strong:** Zhang et al. (Afanasievo), Molodin et al. and Panyushkina et al. (Andronovo, radiometric), Juras et al. (Catacomb), the Anglo-Irish Treaty text (DIFP), Constitution Act 1867, Treaty of Guadalupe Hidalgo, FRUS 1903 dispatch, Royal and Parliamentary Titles Act 1927.

### 26 December 2026, second review (Pacific/Auckland)

Claude's review | Commit 453b35c added anchors, a "Direct card references" list on linked cards, and three new cards. Nothing else in the profiles changed, so every finding in the first review still stands (Carthage 900 BCE, Olmec 1800 BCE, Rome AD 393, the Ireland and New Zealand window overlaps, the mislabelled sources).

- **The link lists follow the one-step rule.** I checked every list against card-links.json: each card links only to cards it shares one direct relationship with, every relationship appears on both of its cards, and every anchor resolves. No shortcut links.
- **28 of the 41 cards still have no links at all**, including pairs where both cards exist and the step is direct:
  - HC-qin → HC-han (206 BCE; Qin collapse, Han founding).
  - HC-eic → HC-raj (1858; Government of India Act 1858).
  - HC-nz-colony → HC-nz-modern (26 September 1907, Dominion status).
  - HC-new-spain-viceroyalty → HC-mex (1821; Treaty of Córdoba). Both cards now exist.
  - HC-luba ↔ HC-lunda (same-date neighbours; the Lunda card itself says Lunda adopted Luba statecraft).
- **Same-date neighbours are missing where the cards exist:** HC-eng ↔ HC-scot (land border, 1603–1707), HC-gb-1707 ↔ HC-ie-kingdom (1707–1800), HC-irish-free ↔ HC-uk-modern (land border from December 1922), HC-col ↔ HC-pan (border after 1903). Felix's rule counts these as one-step links, so they belong in the index.
- **HC-ie-kingdom, HC-new-spain-early and HC-new-spain-viceroyalty are stubs with no source of their own** ("see the linked relations"). Give each a context window and its own source: the Kingdom of Ireland dates from the Crown of Ireland Act 1542; the viceroyalty ran from 1535 to 1821. Label them "stub" until then.


### 26 December 2026, third review (Pacific/Auckland)

Claude's review | Commit 0c1449c adds two sourced fields to HC-uruk. Both check out:

- **CDLI P000602:** I opened the catalogue entry. It is W 21735,4, from Uruk (Warka), period Uruk III (c. 3200–3000 BC), a lexical tablet (the "Archaic Vessels and Garments" list), as the card says. A catalogued excavated object is a primary source (tier 1) for find-place and broad period, and the card is right that it dates nothing else.
- **UNESCO 1481 (Ahwar of Southern Iraq, Uruk component):** an official designation (tier 3), fine for placing a site marker; the card correctly says it is not an ancient perimeter.
- **Fixed from the first review:** HC-uruk no longer rests on one Met essay. The remaining 16 single-source profiles, and every other first-review finding (Carthage 900 BCE, Olmec 1800 BCE, Rome AD 393, the overlapping Ireland and New Zealand windows, mislabelled sources), are unchanged. So are the missing direct links from the second review (Qin–Han, East India Company–Raj, and the others).
- **Still open on Uruk:** the 3400–3000 BCE window and "large urban settlement by around 3200 BC" still rest on the Met essay alone. A peer-reviewed chronology (for example Nissen, *The Early History of the Ancient Near East*, or the German Archaeological Institute's Uruk-Warka reports) would support the start date.
- **Link rule:** the new pointer to WATER-URUK is labelled "related evidence, not a border link" and goes one step only. That's consistent with the rule.


### 26 December 2026, sixth review (Pacific/Auckland)

Claude's review | Adds HC-neo-babylon (a stub; see card-links.md above) and a backlink on HC-achaemenid. HC-achaemenid now has its first link, which partly answers the first review's point that it rested on one Met essay with no connections. Its sources are unchanged, so it still needs a stronger source than the Met essay; the Nabonidus Chronicle and the Cyrus Cylinder are the obvious tier-1 additions.


### 26 December 2026, seventh review (Pacific/Auckland)

Claude's review | Commit d020b99 adds a site reference to HC-ur (UNESCO 1481, Ur component) and says plainly that the Royal Cemetery (c. 2600 BCE) and the Third Dynasty (from c. 2112 BCE) are centuries apart. That answers half of the first review's HC-ur point. The other half is still open: there is no separate Ur III card, so feature-classifications.csv's LEG-05 (Ur at 2000 BCE) still has no matching card to link to. The UNESCO map is an official designation (tier 3), fine for a site marker only, as the card says.


### 26 December 2026, ninth review (Pacific/Auckland)

Claude's review | Adds the HC-saite-memphis stub and a second backlink on HC-achaemenid. HC-achaemenid's own sources are still only the Met essay; the Nabonidus Chronicle, Cyrus Cylinder and Udjahorresnet statue would give it tier-1 support for both of its new links.


---

## [feature-classifications.csv](feature-classifications.csv)

### 26 December 2026 (Pacific/Auckland)

Claude's review | Good that every row says "geometry not independently checked". Problems:

- **LEG-04 egypt (−3000 to −700) as one "boundary" polity: overstated.** That span includes the First, Second and Third Intermediate Periods, when Egypt was divided among rival dynasties, and the Kushite 25th Dynasty. One polity label across 2,300 years hides those breaks. Split by period or classify the long span as "cultural area".
- **LEG-05 ur:** conflicts with HC-ur's 2600–2500 BCE window (see above). Link the two.
- **LEG-10 spain (1530–1880) sourced to the U.S. Office of the Historian: weak and mismatched.** That page covers U.S.–Spanish relations (from 1776), so it cannot support a 1530 polity label. Use a Spanish or academic source (for example J.H. Elliott, *Imperial Spain 1469–1716*).
- **LEG-07 aceh:** source is a single university repository dissertation (tier 4). Add Anthony Reid, *An Indonesian Frontier* (2005), or an equivalent peer-reviewed history.
- **LEG-13 mapuche:** the only source is Chile's national library, a state source on a people whose autonomy Chile contested. Label it as such and add a Mapuche or independent source (for example the 2003 Comisión Verdad Histórica y Nuevo Trato report, or Mapuche historians such as Fernando Pairicán).
- **Strong:** LEG-03 (Olalde et al. 2018, *Nature*) is the one peer-reviewed source here; label it strong.
- **Links:** no row links to its matching historical-context profile.

---

## [maritime-chronology.md](maritime-chronology.md)

### 26 December 2026 (Pacific/Auckland)

Claude's review | Mostly accurate; dates I checked are right (Tordesillas 1494, Zaragoza 1529, Algiers 1795, Tripoli 1796–97, Convention of 1818, North Sea 1882, Sound 30 January 1932, Timor Sea Treaty in force 2 April 2003 to 30 August 2019, U.S. Proclamation 5030 on 10 March 1983, NZ EEZ 1 April 1978, Australian EEZ 1 August 1994, German unification 3 October 1990). Problems:

- **EVT-barbary-west: missing source.** The citation names the U.S. Naval History and Heritage Command *and* the Office of the Historian, and the text relies on "the U.S. State Department account", but only the Navy page is linked. Add the State Department link or drop the claim.
- **EVT-carthage:** Polybius is a good, early literary source (tier 1–2, written about three centuries after the claimed date and dependent on his reading of a bronze tablet). Label it that way, and link it to HC-carthage, which currently gives a conflicting start date.
- **EVT-spain1760:** rests on one judge's dissenting opinion. A dissent is not the Court's finding; the card says so, which is good, but it should cite the royal decree itself or a legal history of it before it is used as evidence of a claim.
- **EVT-venice1446, EVT-ottoman-east, EVT-dutch-north, EVT-british-atlantic:** links go to abstract or listing pages of Cambridge books, not to the text that supports the claim. Give chapter and page.
- **Typo:** "Swedenin the Sound" in the EVT-sound1932 link text.
- **Links:** no event links to the segment rows it governs, or to neighbouring events.

### 28 December 2026, fifteenth review (Pacific/Auckland)

Claude's review | Commits 17db5c5 and 193bd69 add MAR-AUS-NZL-2006, the Australia–New Zealand maritime boundary treaty. The dates are right: signed at Adelaide on 25 July 2004, in force on 25 January 2006. Keeping signature, entry into force and UN registration (4 June 2007, which I didn't check) apart is exactly the discipline the README asks for.

- **Sources:** strong. The UN Treaty Collection entry and the treaty text in the UN *Law of the Sea Bulletin* are primary (tier 1). The two governments' announcements are official but secondary (tier 3), fine for confirming the in-force date. Geoscience Australia's layers are a government dataset (tier 2), correctly treated as a digitisation, not the legal line.
- **The 2005 date is explained, but the ledger still carries it.** MAR-4615's `source_record_date_not_assumed_effective` is 2005-09-30, which the card shows is the corrigendum's publication, not a treaty date. Add that explanation to the CSV row itself (or a column for "what this date is"), since readers of the CSV won't see this note.
- **MAR-1289 and MAR-4020 are identical rows.** The card says they're two parts of the northern line; the CSV doesn't show what distinguishes them. Add the segment (Lord Howe/North Island vs Norfolk/Three Kings) to each row.
- **Related to an open first-review point:** MAR-2068 uses the 1982 Australia–France agreement as a control. The same agreement is MAR-1130's instrument (Heard–Kerguelen), and that row still has a broken "Kerguelen" and a title naming only New Caledonia. The five broken-accent rows are still unfixed.
- **Link rule and Felix's backbones:** these are dated legal events, not chain cards, so the link rule doesn't apply; the controls are rightly labelled "not links in a succession chain". None of this touches the three backbones (Rome–China, Spain–Aztec, UK–Rome–Uruk).


---

## [maritime-segments.csv](maritime-segments.csv)

### 26 December 2026 (Pacific/Auckland)

Claude's review | 212 rows. Problems found by checking every row:

- **MAR-4108 and MAR-4109 (Costa Rica – Nicaragua): date typo.** `source_record_date_not_assumed_effective` is **2008-02-02**, but the ICJ judgment and the linked PDF are dated **2 February 2018**, and `mapped_start` already says 2018-02-02. Change 2008 to 2018.
- **Broken characters in 5 rows.** The file contains the replacement character "�" where accented letters should be: MAR-1130 (Kerguelen), MAR-1135 (Réunion), MAR-1962 (Quitasueño), MAR-2073 (Saint-Barthélemy), MAR-2075 (Curaçao). The original accents were lost before the file was saved, so they must be retyped from the source.
- **MAR-1130: instrument title doesn't match the feature.** The feature is Heard/McDonald – Kerguelen, but the title in the row says "(New Caledonia, Chesterfield Islands)". The 1982 Australia–France agreement covers both areas, so the row needs the full title, or a note that the same instrument covers both.
- **17 rows have no instrument named:** MAR-1228, 1355, 1396, 1401, 1700, 1701, 1791, 1898, 1908, 1961, 1962, 3513, 4097, 4104, 4108, 4109, 4582. Most are court or arbitral cases; name the case and judgment.
- **Every row has the same review_status text.** None of the 212 rows has actually been reviewed. Say "not yet reviewed" until one is.
- **MAR-4611 names "Chagos Archipelago (Republic of Mauritius)".** That follows the 2023 ITLOS judgment, but sovereignty was disputed with the UK for most of the mapped period. Label whose position the name reflects.
- **Checked and fine:** the long gaps between signature and entry into force for Mexico–United States (1978 to 1997) are real, not errors; the Russia–Alaska rows correctly say "provisional application"; Croatia–Slovenia correctly says the award is disputed by Croatia.
- **Source tier:** UN DOALOS and UNTS links are primary (strong). Marine Regions document copies are good secondary copies; cite the UNTS volume first where both exist.

### 26 December 2026, tenth review (Pacific/Auckland)

Claude's review | **Fixed:** MAR-4108 and MAR-4109 now read 2018-02-02, matching the ICJ judgment; no 2008 date remains in the file. The correction note in maritime-chronology.md cites the judgment's operative paragraph (205), a tier-1 source. Still open: the five rows with broken accents and the 17 rows with no instrument named.


---

## [antarctic-evidence.md](antarctic-evidence.md)

### 26 December 2026 (Pacific/Auckland)

Claude's review | The strongest card in the set: it separates landings, claims and treaty positions, and leans on the legal instruments. I checked the Norwegian dates against the cited government white paper: Peter I Island claimed 2 February 1929, annexation affirmed by Royal Decree 6 March 1931, dependency 24 March 1933; Queen Maud Land by Royal Decree 14 January 1939, with the 20°W limit proposed by Britain on 1 September 1939. All match. Problems:

- **ANT-swabia: Polar Record article labelled "(law)".** It is a peer-reviewed study (tier 2), not law.
- **ANT-davis: Cambridge book chapter labelled "(archive)".** It is secondary scholarship. Davis's own log is the primary source; cite it or an edition of it, since the landing itself is disputed.
- **ANT-peter and ANT-pi:** the white paper is a 2015 government report, labelled "archive" in one place and "law" in another. Label it as an official government account (tier 3); cite the 1931 decree and the 1933 Act for tier 1.
- **ANT-smith:** a BAS blog post (tier 3). Add Smith's or the *Williams* records, or a published edition.
- **Overlapping claims not linked:** the British, Chilean and Argentine sectors overlap on the Antarctic Peninsula. The card treats them separately; they should be linked to each other as same-date neighbours, with the overlap stated.
- **Links:** none to neighbouring claims.

---

## [trade-evidence.md](trade-evidence.md)

### 26 December 2026 (Pacific/Auckland)

Claude's review | Good care to say "contact is not a border". Problems:

- **TRADE-indus-dilmun (2000–1700 BCE) conflicts with HC-indus.** HC-indus ends the mature urban phase about 1900 BCE, but this link runs to 1700. Either explain post-urban contact or end at 1900. The only source is a UNESCO listing (tier 3); add Laursen and Steinkeller, *Babylonia, the Gulf Region, and the Indus* (2017), which cites the texts and seals.
- **TRADE-dilmun-ur:** the primary evidence exists and isn't cited: the Old Babylonian merchant letters from Ur (the Ea-nasir archive, published in UET V). Cite them.
- **TRADE-sahara: source is an unofficial, apparently pirated PDF** of the *Cambridge History of Africa* on a third-party site (tier 4 as hosted). Cite the published volume and page, and al-Yaʿqūbī's text in Levtzion and Hopkins, *Corpus of Early Arabic Sources*.
- **TRADE-song-champa:** Zhao Rukuo via Hirth and Rockhill (1911) is a good primary source, but the link is a copy on a heritage blog. Use a library or archive.org copy.
- **TRADE-zimbabwe:** the Kilwa coin claim isn't visibly supported by the UNESCO page cited. Cite the excavation report or Pikirayi, *The Zimbabwe Culture* (2001).
- **TRADE-cook-freight (Paraparaumu–Woodbourne, 1947):** I couldn't check the Railways Statement; it's the only source, so confirm the page reference.
- **TRADE-nagoya, TRADE-shanghai:** FedEx press releases are interested, self-published sources (tier 4). Fine for a launch date, but label them so.
- **Strong, keep:** Crown and Hurst 2009 (cacao, peer-reviewed residue analysis), EA 33 (primary, though royal and interested), Uluburun and Gelidonya excavation reports, Keay (Rome grain), the PLOS ONE obsidian study.
- **Links:** none. TRADE-indus-dilmun and TRADE-dilmun-ur should link to each other, to HC-indus and to HC-ur.

### 26 December 2026, ninth review (Pacific/Auckland)

Claude's review | New entry CONTACT-MELUHHA-INTERPRETER: the Akkadian-period cylinder seal of Shu-ilishu, "interpreter of Meluhha" (Louvre AO 22310, c. 2340–2200 BCE). It's a good find: primary (tier 1), and the strongest early evidence of direct Mesopotamia–Indus contact, because it names a professional interpreter. Parpola's chapter is a fair tier-2 source for identifying Meluhha with the Greater Indus region (still the majority view, though not unanimous). The countercheck using the Penn seal from Ur is a good example of a style label not being a findspot.

- **Felix's direction, one-sided record:** label this "Mesopotamian record only". The Indus script is undeciphered, so there is no Indus-side text of the contact. Also note that the seal has no recorded excavation findspot; its southern Mesopotamian origin rests on style.
- **Link type:** this is exactly the cross-cradle contact Felix asked for, between the Mesopotamia and Indus cradles. Register it as a `contact` link between HC-indus and an Akkadian-period Mesopotamian card (none exists yet), rather than leaving it only in this file.
- **Fits with the earlier review:** this entry dates to before 2200 BCE, which answers part of my first-review point that TRADE-indus-dilmun (2000–1700 BCE) runs past the Indus urban phase. The card rightly says not to splice the two into one itinerary.


---

## [direct-links.md](direct-links.md)

### 26 December 2026 (Pacific/Auckland)

Claude's review | The one-hop rule is stated clearly here and the dates are right (1 May 1707; 1 January 1801; Free State 6 December 1922; Panama 3 November 1903; Tenochtitlan 1521; Audiencia 1527; viceroyalty 1535). Problems:

- **LINK-IE-1922:** the card says CShapes cuts Ireland/UK over on 6 December 1921, exactly one year before the Free State existed (6 December 1922). That looks like a one-year error in either the dataset or the note. Check the CShapes record directly and record the dataset version.
- **The rule isn't applied to the cards themselves.** No LINK row links to the HC profiles it joins (LINK-GB-1707 should link HC-eng, HC-scot and HC-gb-1707), and the UK-to-Mitanni trail breaks this file's own one-hop rule (see below).
- **LINK-MX-1521:** asks for Indigenous and regional accounts but names none. Suggest Nahua sources (the Florentine Codex, Book 12; the Annals of Tlatelolco) and Restall, *Seven Myths of the Spanish Conquest*.
- Sources here are a mix of tier 1 (Acts, treaty texts) and tier 3 (INAH, The Met); label each.

### 26 December 2026, second review (Pacific/Auckland)

Claude's review | Each LINK row now points to its REL entries and has a working anchor. Problems:

- **The card links are absolute URLs pinned to the branch name.** They break if this branch is merged and deleted. Relative links (`card-links.md#rel-0001`) would keep working; card-links.md already admits this risk.
- **LINK-IE-1922's one-year question is still open** (CShapes cutover 6 December 1921 against the Free State's 6 December 1922).


### 26 December 2026, fourth review (Pacific/Auckland)

Claude's review | Commit bffe9d0 gives each claim its own section and adds the Irish Government's referendum guide for LINK-IE-1937 (approved 1 July 1937, in force 29 December 1937). Those dates are right, and an official government publication is a reasonable source for them (tier 3; the Constitution itself remains the tier-1 source).

- **Fixed from the second review:** the 1937 date is now exact.
- **Still open:** LINK-IE-1922's one-year question (CShapes cutover 6 December 1921 against the Free State's 6 December 1922); the UK rows still cite Parliament's explainer pages, not the Acts on legislation.gov.uk; card links are still absolute URLs pinned to the branch name.
- **New duplication:** each claim's evidence and countercheck now appear twice, in the table and again in the new section. If one copy is edited and the other isn't, they'll disagree. Keep one and point to it from the other.


### 26 December 2026, fifth review (Pacific/Auckland)

Claude's review | Commit 2ee7d38 rewrites LINK-IE-1922. The dates are now right and kept apart: treaty signed 6 December 1921; Free State constitution in force 6 December 1922; Northern Ireland's opt-out resolution 7 December 1922; boundary agreement 3 December 1925. Articles 11–12 of the treaty are the right articles (the Northern Ireland opt-out and the Boundary Commission).

- **Fixed from the first and second reviews:** the one-year question is answered. The dataset (CShapes 2.0, as embedded in the atlas) starts the new UK and Ireland on 6 December 1921, the treaty signing date, a year before the Free State existed. The card now says plainly that this is a data cutoff, not a legal date, and gives before/at/after test dates. That is the right way to handle it.
- **Can't be checked from the repo:** the card calls the dataset cutoff "verified", but the atlas records it refers to aren't in this folder. Cite the CShapes 2.0 file and version (or the record IDs) so someone else can check it.
- **Sources:** the treaty text (DIFP) and the 1922 Constitution Act on legislation.gov.uk are primary (tier 1). I couldn't read the Act's PDF to confirm section 1, because it is a scanned image with no text; the reference itself fits the Irish Free State Constitution Act 1922. The Dáil centenary debate is a parliamentary record, but as a 2022 commemorative speech it is a secondary account of 1922 (tier 3), not evidence of the date. The House of Commons Library briefing is tier 3.
- **Still open:** the UK rows still cite Parliament's explainer pages, not the Acts; the evidence text is still duplicated between the table and the per-claim sections (both copies were updated together this time, which is good).


### 26 December 2026, sixth review (Pacific/Auckland)

Claude's review | New claim LINK-BAB-539 (commit cd7325d). The history is right and carefully scoped: the Nabonidus Chronicle (BM 35382, column iii) has the battle at Opis, Ugbaru's army entering Babylon on 16 Tashritu (month VII) and Cyrus entering on 3 Arahsamnu (month VIII), 539 BCE. Keeping the army's entry and Cyrus's arrival apart, and refusing to spread the date across the whole empire, is good practice.

- **Sources:** the chronicle itself is the strongest possible source (tier 1, a near-contemporary Babylonian record, though compiled by scribes later and possibly edited under Persian rule). But both links go to teaching websites, Livius.org and an Oxford teaching page (tier 3 hosts). Cite the standard edition too: Grayson, *Assyrian and Babylonian Chronicles* (1975), no. 7, or Glassner, *Mesopotamian Chronicles* (2004), no. 26.
- **Countercheck I couldn't confirm:** the Schneider article (Asiana) is a sound kind of source (peer-reviewed, tier 2), and the point it makes is a good one: a scribe at Uruk still dated a tablet by Nabonidus after Babylon fell. But the journal's site blocked my request, so I couldn't read page 128. Give the author's full name, article title and year, and ideally the tablet's own museum number (for example its YOS or NBC number), so the claim can be checked against the tablet itself.
- **Counter-evidence to add:** the Cyrus Cylinder (BM 90920) presents the takeover as peaceful and welcomed. The card's point about the fighting at Opis is the right check against it; cite the Cylinder explicitly as interested royal propaganda so readers see both sides.
- **Duplication:** the claim is again written out twice (table and section). Both copies match today.


### 26 December 2026, ninth review (Pacific/Auckland)

Claude's review | New claim LINK-EG-525 (commit 018ba33): Cambyses II takes Memphis in 525 BCE. The history is right: victory at Pelusium, then Memphis, with Psamtik III the last Saite king. The warning not to turn regnal years into absolute dates is well chosen. The Serapeum stela (Louvre IM 4133) shows it: the Apis bull buried in "year 6 of Cambyses" counts his years from his Persian accession in 530, not from the conquest.

- **Sources:** the Louvre stela is primary (tier 1). The *Encyclopaedia Iranica* entries by Dandamayev and Bresciani are signed scholarly reference articles (tier 2). UCL Digital Egypt is a teaching site (tier 3).
- **Missing primary accounts:** the main ancient narrative is Herodotus 3.1–16, a Greek account written about 80 years later and hostile to Cambyses; cite it and label it so. The one Egyptian eyewitness is the inscribed statue of Udjahorresnet (Vatican Museums 22690), a Saite official who served Cambyses. It's primary but interested, because he was justifying his own service to the conqueror.
- **The card rightly says** Memphis and Babylon are two separate local conquests sharing the Achaemenid endpoint, not a Babylon–Egypt succession.


### 30 December 2026, seventeenth review (Pacific/Auckland)

Claude's review | Commit 4c0de35 adds the Colombia–Panama boundary treaty's dates to LINK-CO-PA-BORDER: signed at Bogotá on 20 August 1924, ratifications exchanged on 31 January 1925. Those dates are right, and the sources are strong: the League of Nations Treaty Series text (no. 841) is primary (tier 1), and Colombia's foreign ministry treaty registry is an official record (tier 1–2). Keeping signature, entry into force and the later ground survey apart, and not moving the map line for any of them, is right.

- **Missing, and worth a challenge:** Colombia did not recognise Panama's independence in 1903. It kept its claim to the isthmus until after the 1914 Thomson–Urrutia Treaty with the United States took effect in the early 1920s, and the 1924 treaty is also Colombia's formal settlement with Panama. So from 1903 to the early 1920s the border was a real, held line (de facto), but one side disputed it. Label REL-0018's early years "de facto adjacency; not recognised by Colombia until the 1920s" and cite the Thomson–Urrutia Treaty and Colombia's recognition separately.


### 1 January 2027, nineteenth review (Pacific/Auckland)

Claude's review | Commit c6d10c5 answers the seventeenth review's recognition point. **Fixed.** LINK-CO-PA-BORDER now separates: de facto neighbours from 3 November 1903; Colombia's recognition of Panama in the Thomson–Urrutia Treaty with the United States (signed 6 April 1914, US Senate consent April 1921, ratifications exchanged 1 March 1922); and the Colombia–Panama boundary treaty (signed 20 August 1924, in force 31 January 1925). Those dates are right, and the card correctly notes that Panama wasn't a party to the 1914 treaty. Sources are strong: FRUS 1922 and both League of Nations Treaty Series texts are primary (tier 1).


---

## [ancient-water-evidence.md](ancient-water-evidence.md)

### 26 December 2026 (Pacific/Auckland)

Claude's review | Strong sources throughout: Ghoneim et al. 2024, Sheisha et al. 2022, Singh et al. 2017 and the USGS Provo shoreline study are peer-reviewed or official survey work (tiers 1–2), and the card is careful about what a core can and can't show. Problems:

- **WATER-AHRAMAT:** the plotted trace is a hand adaptation of a published figure. Label it "derived" and ask the authors for their georeferenced data before treating it as a location.
- **WATER-FAIYUM:** cites a DOI only, with no authors or year. Add them so the source can be checked without following the link.
- **WATER-GHAGGAR:** directly relevant to HC-indus (same dates, same region) but not linked. It is also counter-evidence to some popular "Saraswati" claims; keep that framing.
- **Links:** none to the profiles these traces bear on (Old Kingdom Egypt has no profile at all; WATER-GHAGGAR ↔ HC-indus).

### 26 December 2026, third review (Pacific/Auckland)

Claude's review | New entry WATER-URUK. I checked the cited record at UCL: Jotheri, Altaweel, Tuji, Ama, Pennington, Rost and Watanabe (2018), *Quaternary International* 483: 57–69, DOI 10.1016/j.quaint.2017.11.037. The abstract supports what the card says (five cores, radiocarbon-dated, freshwater throughout, canals laid over natural channels). This is peer-reviewed field research (tier 2, with tier-1 core data), a strong source. The card's caution that being near Uruk can't date a channel is right.

- **Minor:** "Jotheri et al." with the DOI is enough to find it. WATER-FAIYUM still needs the same treatment (it gives a DOI only, with no authors or year).
- **Link rule:** it links one step to HC-uruk, and HC-uruk links back. Good.


---

## [uk-to-mitanni.md](uk-to-mitanni.md)

### 26 December 2026 (Pacific/Auckland)

Claude's review | The card is honest that this is a "research trail, not continuous border proof". As a chain under Felix's one-hop rule, it doesn't hold together:

- **UKM-04: the chain breaks at Britannia → Eastern Roman Empire.** After the division of 395, Britain belonged to the Western half, and Roman rule there ended around 410; it was never governed as part of the Eastern empire. Going Britannia → Roman Empire → Eastern Rome is two hops through the whole empire, not a link for the territory of Britain. Fix: end the British line at Roman Britain; start any eastern line from a named eastern province (for example Mesopotamia or Syria) with its own dates.
- **UKM-05 is contact, not succession.** Rome ↔ Parthia/Sasanians is rivalry. direct-links.md says contact "may guide research but [is] not a border or succession link", so by Cecil's own rule this row can't be part of the chain. The trail has no valid link from Britain to Iran.
- **Missing steps:**
  - **UKM-06:** the **Argead** (Macedonian) empire of Alexander and his successors sits between the Achaemenids and the Seleucids. The countercheck mentions Alexander but there is no row for it.
  - **UKM-08:** Mitanni's western lands fell to the **Hittites** under Šuppiluliuma I (mid-fourteenth century BC) before Assyria absorbed Hanigalbat. A Hittite row is missing.
- **UKM-07: the Median "empire" is disputed.** Whether a Median state with imperial reach existed is debated (Sancisi-Weerdenburg, "Was there ever a Median empire?", 1988; Lanfranchi, Roaf and Rollinger, eds., *Continuity of Empire (?)*, 2003). Mark it "disputed".
- **Rows with more than one hop:** UKM-03, UKM-04, UKM-07 and UKM-08 each chain three polities in one row. Split each into one-hop rows.
- **Sources:** the ORACC editions of royal inscriptions (UKM-08) are primary and strong but **interested** (royal claims). Every other row rests on a museum or heritage-site explainer (tier 3). For Britain, add primary and peer-reviewed sources (Gildas, Bede, and the archaeology of late Roman Britain, for example Esmonde Cleary, *The Ending of Roman Britain*).
- **Links:** UKM rows don't link to the matching HC profiles (HC-uk-union, HC-gb-1707, HC-eng, HC-achaemenid, HC-parthia, HC-rome).

### 26 December 2026, second review (Pacific/Auckland)

Claude's review | The new "Related evidence cards" list is honestly labelled as research pointers, and each row points only to cards at its own step, so it doesn't break the one-step rule. It doesn't fix the trail itself: the Britannia → Eastern Rome break, the contact-only Rome ↔ Parthia row (UKM-05, which still points to both cards), the missing Argead and Hittite steps, and the rows that pack two or three steps into one all remain. UKM-08 has no card to point to; a Mitanni/Hanigalbat card sourced to the ORACC texts would close that.

### 27 December 2026, fourteenth review (Pacific/Auckland)

Claude's review | Commit fe95a8e adds LINK-NIS-363: Rome hands Nisibis to the Sasanian king Shapur II in AD 363, under the treaty Jovian made after Julian's death. The facts are right, including Ammianus 25.7.9–11 (Nisibis among the ceded places) and 25.9.1–6 (Bineses takes the citadel; the citizens are ordered out), and Ephrem's move to Edessa.

- **This is the most useful addition to the trail so far.** UKM-05 was only "contact and rivalry", which can't count as a link. Nisibis is a real, dated, one-place transfer from Roman to Sasanian rule, so it gives the Rome → Persia step that the first review said was missing. Register it in card-links.json as a relationship (it currently lives only in this file), with type `negotiated cession`.
- **Sources:** Ammianus is stronger than the card says. He served on Julian's campaign and was on the retreat, so he is an eyewitness (tier 1), though hostile to Jovian, as the card notes. Two more eyewitness or near-contemporary sources to add: Eutropius 10.17 (also on the campaign) and Ephrem the Syrian's *Hymns against Julian*, written by a Nisibis resident who had to leave (primary, Christian and interested). Iranica and Brock's dictionary are tier 2. No Persian-side account survives, so label it "Roman and Syriac sources only", per Felix's direction.
- **Missing start date for Roman Nisibis.** The Roman card only covers the moment before 363. Rome gained Nisibis under the peace with Narseh in 298/299 (often called the Peace of Nisibis); give HC-nisibis-roman-363 that start and its source (Petrus Patricius, fragment 14, is the main text).
- **A suggestion for the UK–Rome–Uruk backbone:** Nisibis is in the upper Habur region, which was Mitanni's heartland and later the Assyrian province of Naṣibina. A single-place chain at Nisibis (Assyrian → … → Parthian → Roman 298/299 → Sasanian 363) would tie the Roman step directly to the Assyrian and Mitanni evidence already in UKM-08, using one city with dated evidence instead of whole-empire jumps. That's the "dated site evidence in the Habur region" the card itself asks for.
- **Link rule:** the two Nisibis cards link only to each other, one step. Good.


---

## [card-links.md](card-links.md)

### 26 December 2026, second review (Pacific/Auckland)

Claude's review | A new index of 11 direct relationships between cards. The structure is good: one relationship per entry, a type, a date and a pointer to the evidence row in direct-links.md, with no shortcut links. Every entry is one step. Problems with the history in it:

- **REL-0005 is mislabelled "partition".** Ireland was partitioned under the Government of Ireland Act 1920, with Northern Ireland in place from 3 May 1921. December 1922 is the Irish Free State's establishment (6 December) and Northern Ireland's opt-out (7 December). Call it "independence (dominion status)" and give the exact date; partition, if wanted, is its own 1921 entry.
- **REL-0007 says only "1937".** The Constitution of Ireland came into force on 29 December 1937. Use the exact date.
- **REL-0008 dates the Ireland–UK land border to 1937.** The border existed from December 1922, so the period 1922–1937 has no neighbour link at all. Add an HC-irish-free ↔ HC-uk-modern adjacency from December 1922 and keep the 1937 entry as a continuation.
- **REL-0010 "conquest" 1521** is fine as the fall of Tenochtitlan, but the Aztec card lists no neighbouring polities (Tlaxcala, the Tarascan state) that a same-date link would need.
- **Source strength:** every entry inherits its evidence from direct-links.md, where the UK entries rest on Parliament's explainer pages (tier 3), not the Acts themselves (tier 1). Link the Acts on legislation.gov.uk.

### 26 December 2026, fourth review (Pacific/Auckland)

Claude's review | REL-0007 now carries the exact date, 29 December 1937, labelled "constitutional commencement". **Fixed.**

Still open from the second review: REL-0005 is still typed "partition" and dated only "1922-12" (partition was the 1921 Government of Ireland Act arrangement; 6 December 1922 is the Free State's establishment); REL-0008 still dates the Ireland–UK land border to 1937, so the Free State–UK border from 1922 to 1937 has no link; and the missing direct links (Qin–Han, East India Company–Raj, NZ colony–Dominion, New Spain–Mexico, Luba–Lunda) and same-date neighbours (England–Scotland, Great Britain–Kingdom of Ireland, Colombia–Panama) are still absent.


### 26 December 2026, fifth review (Pacific/Auckland)

Claude's review | REL-0005 is now "constitutional separation", dated 6 December 1922, with Northern Ireland's 7 December resolution and the 1925 agreement kept separate. **Fixed** (raised in the second review).

Still open: REL-0008 still dates the Ireland–UK land border to 1937, so the Irish Free State–UK border from December 1922 to 1937 has no link. A one-step adjacency from HC-irish-free to HC-uk-modern, dated 7 December 1922 (when Northern Ireland opted out), would close it. The missing direct links and same-date neighbours listed in the second review are also still absent.


### 26 December 2026, sixth review (Pacific/Auckland)

Claude's review | REL-0012 (Neo-Babylonian rule at Babylon → Achaemenid Empire, 539 BCE) is one step, appears on both cards, and every link in the folder still resolves. It follows the one-step rule.

- **HC-neo-babylon is another stub** with no context window and no source of its own. Give it a window (626–539 BCE, from Nabopolassar to Nabonidus) and a source, and note that it has no link back to an earlier card (Neo-Assyrian), so the chain toward Uruk still stops here.
- **Still open:** REL-0008's 1937 border date and the missing direct links and same-date neighbours from the second review.


### 26 December 2026, ninth review (Pacific/Auckland)

Claude's review | REL-0013 (Saite Dynasty at Memphis → Achaemenid Empire, 525 BCE) is one step, appears on both cards, and every link in the folder still resolves (43 cards, 13 relationships). It follows the one-step rule.

- **Felix's cradle direction:** this is the first registered link touching the Egypt cradle, but at its late end. The Egypt chain itself (Early Dynastic → Old Kingdom → … → New Kingdom → Third Intermediate → Saite) has no links yet. HC-saite-memphis is another stub with no dates of its own (Dynasty XXVI: 664–525 BCE) and no link back to an earlier Egyptian card.
- **Link types:** there are now nine types, including both "conquest" and "local conquest". Felix asked for contact/trade links as a separate type; none is registered yet (see trade-evidence.md below). Define the list of allowed types in the README so they stay consistent.


### 26 December 2026, tenth review (Pacific/Auckland)

Claude's review | Commits 316819b and 3dfc90e add five links (REL-0014 to REL-0018). All are one step, appear on both cards, and every link in the folder resolves (44 cards, 18 relationships).

**Fixed from earlier reviews:**
- **All four missing same-date neighbours from the second review are now in:** England–Scotland (REL-0015), Great Britain–Kingdom of Ireland across the Irish Sea (REL-0016), Irish Free State–UK from 7 December 1922 (REL-0017) and Colombia–Panama from 3 November 1903 (REL-0018). The dates and evidence are right; the Colombia–Panama entry correctly separates the 1903 separation from the 1924 boundary treaty, and REL-0016 correctly says there's no land border.
- **REL-0008's 1937 date** is corrected: the border dates from December 1922, and the Ireland card name applies from 29 December 1937.

**New points:**
- **REL-0015, England–Scotland gap is slightly too wide.** It drops 1649–1659 entirely. Scotland stayed a separate kingdom after Charles I's execution in January 1649: it proclaimed Charles II and crowned him at Scone on 1 January 1651. Incorporation into the Commonwealth came after the English conquest of 1651–52 (Tender of Union 1652, Ordinance of 12 April 1654). So the two were still separate neighbours, at war, in 1649–1651. Start the gap at 1652 (or 1654, the ordinance), not 1649.
- **REL-0008 and REL-0017 now overlap in the data.** REL-0008's date field says "1922-12", but it links the Ireland card, which only applies from 29 December 1937. A program reading the dates would show both links for 1922–1937. Give REL-0008 the start date 1937-12-29 and keep "border existing since December 1922" in its note.
- **REL-0014 (Alexander at Babylon, October 331 BCE)** is right. The Babylonian Astronomical Diary (BM 36761 + 36390) is a primary, contemporary source (tier 1) and correctly separates Gaugamela (1 October 331) from the entry into Babylon later that month. Arrian and Curtius are later Greek and Roman accounts (tier 2 as narrative, written centuries after); Badian's Iranica article is tier 2. This adds the Argead step the first review said was missing from the trail.


### 30 December 2026, seventeenth review (Pacific/Auckland)

Claude's review | REL-0018 now carries the 1924 signature and 1925 entry-into-force dates as captions, with the 1903 start unchanged. Correct, and still one step. The recognition point above applies here too. In card-links.json the date field is still free text ("1903-11-03 onward"), as flagged in the tenth review.


### 1 January 2027, nineteenth review (Pacific/Auckland)

Claude's review | REL-0018's caption now carries the 1922 recognition as well as the 1924–25 treaty, with the 1903 start unchanged. Correct and still one step (44 cards, 18 relationships, all links resolve). In card-links.json the date field remains free text ("1903-11-03 onward").


---

## [card-links.json](card-links.json)

### 26 December 2026, second review (Pacific/Auckland)

Claude's review | The JSON matches card-links.md and the in-card lists exactly (41 cards, 11 relationships, every relationship listed on both of its cards, no broken targets). Two small points: dates mix full dates ("1707-05-01"), months ("1922-12") and years ("1937"), so add a precision field or use full dates where known; and all URLs are absolute and pinned to the branch name, as in direct-links.md. The historical problems are the same as in card-links.md above.

### 26 December 2026, fourth review (Pacific/Auckland)

Claude's review | REL-0007's date and date_role match card-links.md. The JSON and markdown are still consistent with each other. The mixed date precision noted in the second review remains (REL-0005 "1922-12", REL-0008 "1937", REL-0010 "1521").


### 26 December 2026, fifth review (Pacific/Auckland)

Claude's review | REL-0005's new type, date, date_role and scope match card-links.md. The two files are still consistent.


### 26 December 2026, sixth review (Pacific/Auckland)

Claude's review | REL-0012 matches card-links.md (42 cards, 12 relationships, backlinks complete). Its date is written "539 BCE", while the others use ISO forms like "1707-05-01". A BCE year needs a consistent machine-readable form (for example "-0538" in astronomical year numbering, with the convention stated), or programs reading this file will mis-sort it.


### 26 December 2026, ninth review (Pacific/Auckland)

Claude's review | REL-0013 matches card-links.md; backlinks are complete. Its date is "525 BCE", the same non-ISO format flagged for REL-0012.


### 26 December 2026, tenth review (Pacific/Auckland)

Claude's review | Matches card-links.md (44 cards, 18 relationships, backlinks complete). The new date fields are free text ("1603–1648; 1660–30 April 1707", "1903-11-03 onward", "October 331 BCE"), which programs can't sort or filter. Split them into `start` and `end` fields in one format, with a note field for the human wording.


---

## [colonial-frontier-leads.md](colonial-frontier-leads.md)

### 26 December 2026, third review (Pacific/Auckland)

Claude's review | Two leads, honestly labelled "notes for review, not registered card relationships". The dates are right: the Treaty of Paris was signed 10 February 1763, and Article VII does run the line along the Mississippi, the Iberville and lakes Maurepas and Pontchartrain, with New Orleans excepted; Los Adaes was re-established in 1721 and became the capital of the Province of Texas in 1729. Problems:

- **MISS-1763 leaves out the instrument for the western half.** France ceded Louisiana west of the Mississippi (and New Orleans) to Spain in the secret Treaty of Fontainebleau, 3 November 1762, before the Paris treaty. The card mentions "the western cession to Spain" as something to check; cite Fontainebleau as the source for it. The Avalon transcription of the Paris treaty is a good primary text (tier 1).
- **RED-1729 rests on one National Park Service page (tier 3).** For the Spanish side, the Aguayo expedition records and Bolton's *Texas in the Middle Eighteenth Century* (1915); for the French side, the founding of Natchitoches (1714) needs its own source. The card says the area is Caddo homeland but cites no Caddo source; the Caddo Nation's own history and Timothy Perttula's work on Caddo archaeology would fill that.
- **"Mexican funding, if documented" is an unsourced hypothetical.** Either cite a record of the funding or drop the sentence; as written it raises a claim the card has no evidence for.
- **Link rule:** neither lead links to any card. RED-1729 concerns the Province of Texas, so it should point one step to HC-new-spain-viceroyalty (as a lead, not a relationship), and a French Louisiana card would be its same-date neighbour.

---

## [uk-to-uruk-leads.md](uk-to-uruk-leads.md)

### 26 December 2026, fourth review (Pacific/Auckland)

Claude's review | Four leads, clearly labelled as candidates with no relationship IDs. This is the honest way to handle the trail, and it answers two first-review points: it no longer routes Britain through the Eastern Roman Empire, and it states the post-Roman gap openly (URUK-GB-GAP) instead of bridging it. The dates are right: the Laws in Wales Act is 1535; Æthelstan took York in 927, the Eamont meeting was 12 July 927, and York was lost again after his death in 939; Roman rule in Britain conventionally ends in AD 410; Pompey annexed the remaining Seleucid territory in Syria in 64 BCE, with provincial organisation in 63.

Sources, strongest first:
- **Tier 1:** the Laws in Wales Act text on legislation.gov.uk (URUK-UK-1535).
- **Tier 2:** the two *Cambridge Ancient History* chapters (Kennedy; Musti) and the Cambridge chapter on the origins of the English kingdom. Name that chapter's author: the card gives only the title. For York, the primary sources it mentions (the Anglo-Saxon Chronicle recensions) should be cited by manuscript, for example the D and E texts for 927.
- **Tier 3:** Historic England's period guide for AD 410. Fine for a conventional date; for the end of Roman rule itself, add Zosimus 6.10 (the "Honorius rescript", with its known dating problems) and a peer-reviewed survey such as Esmonde Cleary, *The Ending of Roman Britain*.

Problems:
- **URUK-YORK-927:** "after his death in 939" has no name before it; say Æthelstan.
- **URUK-SYRIA-0064 needs a Roman Republic card.** The card itself says to name the Roman Republic, but HC-rome starts in 27 BCE, so there is nothing to link 64 BCE to. Without a Republic card, the Syria lead can't connect one step to anything.
- **The trail has large unacknowledged gaps between Syria and Uruk.** From Seleucid Syria to Uruk at 3200 BCE there are roughly three thousand years and at least the Seleucid, Achaemenid, Neo-Babylonian, Assyrian, Old Babylonian, Ur III and Akkadian steps. URUK-GB-GAP names the British gap, but nothing names this one. Add a gap entry like URUK-GB-GAP for it.
- **The Uruk endpoint claim is fair but needs a source.** "Early cities with material evidence of writing" is supported for Uruk (the CDLI tablet in HC-uruk), but proto-writing of similar date is reported from Abydos in Egypt (tomb U-j, c. 3250–3200 BCE; Dreyer 1998). The card already says it doesn't rank Uruk first; citing the Egyptian case would show why.
- **Link rule:** the leads point only to HC-eng, HC-uruk and the Mitanni trail. Each lead should point one step to its own endpoint cards once they exist (Kingdom of the English, Roman Britain, Roman Republic, Seleucid Empire), and no further.

### 26 December 2026, sixth review (Pacific/Auckland)

Claude's review | The new note correctly says REL-0012 closes neither the Roman Britain gap nor the gap to early Uruk. The Syria-to-Uruk gap entry asked for in the fourth review is still missing; with REL-0012 in place, it now runs from Neo-Babylonian Babylon back to Uruk III, through at least the Assyrian, Old Babylonian, Ur III and Akkadian periods.


### 26 December 2026, seventh review (Pacific/Auckland)

Claude's review | New lead URUK-UR3: Utu-hegal of Uruk and Ur-Namma of Ur. The substance is right. Gadd's *Cambridge Ancient History* chapter ("Babylonia, c. 2120–1800 B.C.", 1971), which I checked, says Ur-Namma first appears as Utu-hegal's deputy over Ur, not yet as king, and that the Third Dynasty of Ur began from that appointment. So the honest link type is "deputy who became king", not conquest; the card is right not to claim a war.

- **Sources:** the royal inscription (RIME 2.13.6.2001) and the two door sockets are primary (tier 1), though royal building inscriptions are interested claims. I couldn't open the three CDLI pages to check the line numbers and catalogue details, because the fetch service had hit its limit for that site, not because CDLI refused. The Cambridge chapter is peer-reviewed (tier 2) but from 1971; add a current treatment, for example Sallaberger and Westenholz, *Mesopotamien: Akkade-Zeit und Ur III-Zeit* (1999), and Frayne, *Ur III Period* (RIME 3/2, 1997), which edits Ur-Namma's inscriptions. It has been suggested that the two men were related, which would make this a family succession; worth checking in Frayne.
- **The Sumerian King List's "conquest" wording** should be labelled as what it is: a later, ideological composition (tier 2–3 as evidence for events), which the card rightly does not follow.
- **Link rule and the backbone:** this is the first lead at the early end of the Babylon-to-Uruk gap (priority backbone 3). It points only to HC-uruk and HC-ur, both of which it says are the wrong period, so it can't be registered yet. It needs two period cards: Uruk under Utu-hegal (c. 2119–2112 BCE) and Ur III (c. 2112–2004 BCE). Then the link Uruk → Ur III is one step, and Ur III → Isin/Larsa → Old Babylonian → … → Neo-Babylonian is the remaining stretch to REL-0012.


### 26 December 2026, tenth review (Pacific/Auckland)

Claude's review | New lead URUK-BABYLON-311 (Seleucus's return to Babylon). The Diadochi Chronicle (BCHP 3) is primary but partly restored, which the card says; the BM 22022 tablet dated by Alexander IV's sixth year in May 311 BCE is primary evidence of who scribes recognised, which the card rightly keeps apart from who held power. Chrubasik and Stevens is peer-reviewed (tier 2). Correctly left as a lead: the Antigonid interlude (c. 315–311 BCE) needs its own card before Alexander → Seleucid can be one step.


### 26 December 2026, eleventh review (Pacific/Auckland)

Claude's review | Commit fc84899 revises URUK-UR3 and adds UR-FALL-2004.

- **URUK-UR3 correction, a good catch.** The ETCSRI edition (Oracc, a scholarly edition, tier 1–2) marks part of the name "Ur-Namma" as restored in the key inscription, so the "deputy of Utu-hegal" reading is weaker than the CDLI composite and Gadd's 1971 chapter suggest. This also weakens what my seventh review said ("the substance is right"): it rests on a partly restored name. Sharlach (tier 2, current scholarship) now covers the disputed identification and the suggested kinship, which answers my request to check that. The card now treats the Sumerian King List as literary, not a record of events, which is right.
- **UR-FALL-2004 (Ur III falls to Šimaški and Elam):** accurate. Vallat's Iranica article (tier 2) gives c. 2004 BCE; the *Lament for Sumer and Urim* (Oracc/ETCSL) is a later literary composition, rightly not used for dates; NBC 7553 is a primary administrative tablet (tier 1), with its uncertain findspot noted. Keeping the Elamite capture and Išbi-Erra of Isin's later expulsion of the garrison as two separate events is correct.
- **State the chronology.** "c. 2004 BCE" is the middle chronology; other chronologies move every date before about 1500 BCE by decades. Say "middle chronology" on every Mesopotamian date so they can't be mixed with dates on another system.
- **Backbone progress:** with URUK-UR3 and UR-FALL-2004, the early end of the Babylon–Uruk gap now has leads for Uruk → Ur III → Elamite Ur → Isin. They stay unregistered until the period cards (Uruk under Utu-hegal, Ur III, Isin) exist, which is the right call.


### 31 December 2026, eighteenth review (Pacific/Auckland)

Claude's review | Commit b63a981 adds URUK-ALFRED-GUTHRUM, the peace between Alfred of Wessex and Guthrum of East Anglia. The frontier clause is described correctly (up the Thames, up the Lea to its source, straight to Bedford, up the Ouse to Watling Street), and so are the surviving copies in Cambridge, Corpus Christi College MS 383. Treating the date as disputed (most say 886–890, after Alfred took London in 886; an earlier date near 878 has been argued) is right, and so is refusing to stretch the line along Watling Street to Chester.

- **Sources:** the treaty text is primary (tier 1), though it survives only in later copies, as the card says. The 1915 translation on the Fordham Internet Medieval Sourcebook is public domain but a tier-3 host; cite the standard edition (Liebermann, *Die Gesetze der Angelsachsen*) and a modern translation (Keynes and Lapidge, *Alfred the Great*, 1983). Foot's *Transactions of the Royal Historical Society* article is peer-reviewed (tier 2). I couldn't check the 2025 Purkiss article in the *English Historical Review*, so its Stony Stratford point is unverified by me.
- **Missing primary evidence for the date:** the *Anglo-Saxon Chronicle* entries for 878 (Guthrum's defeat at Edington and baptism) and 886 (Alfred occupies London) are the evidence both dating camps rely on. Cite them by year and manuscript.
- **One-sided:** every source is English-side; no Danish or Scandinavian account survives. Label it so.
- **Felix's backbones:** this sits on the UK end of UK–Rome–Uruk. It's a same-date neighbour link (Wessex ↔ Guthrum's East Anglia), so it helps build the English chain between the end of Roman Britain and the 927 York step. It needs the two polity cards the card itself asks for (Wessex under Alfred; Guthrum's East Anglian kingdom). Note that the Norman route already proposed for this backbone doesn't depend on it.


### 1 January 2027, nineteenth review (Pacific/Auckland)

Claude's review | URUK-ALFRED-GUTHRUM now has what the eighteenth review asked for. **Fixed:** it cites the Anglo-Saxon Chronicle (manuscript A) for 878 (Edington, Guthrum's baptism), 886 (London) and 890 (Guthrum's death); it names the standard edition (Liebermann) and modern translation (Keynes and Lapidge, pp. 171–172); and it labels the sources English-side only. Correct.

- **Minor:** the Chronicle transcription is from anglo-saxon-chronicle.com, an enthusiast site (tier 3 host). For manuscript A, cite Bately's edition (*The Anglo-Saxon Chronicle: A Collaborative Edition*, vol. 3, MS A, 1986) alongside it.
- **Honest limit kept:** the card says it hasn't read the editions itself and the treaty's exact date is still unresolved. Good.


### 2 January 2027, twentieth review (Pacific/Auckland)

Claude's review | Commit 1c4cefe adds the scholarly edition the nineteenth review asked for: Bately's *Anglo-Saxon Chronicle: A Collaborative Edition*, vol. 3, MS A (1986). **Fixed.** It also adds a point I hadn't raised and that is right: the Chronicle's early annals in manuscripts A, B and C come from one shared Alfredian compilation, and Asser drew on the same material, so the repeated 878 and 886 entries are not independent witnesses. Counting them as several sources would overstate the evidence.

- **Sources:** Bately's 1991 study of the Chronicle's textual relationships is scholarly work (tier 2); Keynes's Kemble project pages are a leading specialist's own summary (tier 2–3); the St Andrews Fontes catalogue is used only to confirm the bibliography (tier 3), which the card says. The card is honest that it hasn't read the full edition.
- **Nothing else changed,** and the treaty's date range (878–890, most likely 886–890) stays as it was, which is right.


---

## [literature-disruption.md](literature-disruption.md)

### 26 December 2026, fifth review (Pacific/Auckland)

Claude's review | New card (commit d2824f9). Good discipline throughout: no loss counts, "unknown" rather than zero, and dispersal kept apart from destruction. The Syon dates fit the record as I know it (dissolution 1539; arrival in Lisbon 1594; Lisbon convent fire 1651). Problems:

- **LIT-ALEX-48: the witnesses are later than the card suggests, and the strongest counter-evidence is missing.** Plutarch (writing c. AD 100) and Cassius Dio (c. AD 230) are 150 to 280 years after the event, not "late ancient". Three sources should be added:
  - **Seneca, *De Tranquillitate Animi* 9.5**, the earliest surviving report (c. AD 49), which cites Livy for 40,000 books burned.
  - **Cassius Dio 42.38.2 read closely:** Dio puts the burned books in storehouses near the docks, not in the Library. Many historians read this as books in warehouses (perhaps for export), which argues *against* the Library itself burning. The card should say so.
  - **Strabo, *Geography* 17.1.8:** Strabo was in Alexandria about 25 BCE and describes the Mouseion as functioning. That is direct evidence that the institution survived the fire.
- **Sources for Alexandria:** the Open University (OpenLearn) course pages are a convenient tier-3 host for translated extracts. Cite the texts by standard edition (for example the Loeb volumes) so readers can check the Greek and Latin; for a modern assessment, Roger Bagnall, "Alexandria: Library of Dreams" (*Proceedings of the American Philosophical Society* 146, 2002) is a strong peer-reviewed source.
- **Syon sources:** the British Library catalogue entry for Arundel MS 146 is a primary finding aid (tier 1 for what the manuscript is and where it is). The University of Exeter exhibit is tier 3, though credible because Exeter holds the Syon Abbey collection; for 1594 and 1651, cite the underlying documents or a peer-reviewed history (for example the Syon Abbey volumes edited by E.A. Jones and Alexandra Walsham, *Syon Abbey and its Books*, 2010).
- **Link rule:** the four Syon entries form a natural chain (1539 → 1594 → 1607 → 1651) but don't link to each other. Each should link only to the entry before and after it. LIT-ALEX-48 has no card to link to; a Ptolemaic Egypt card would be its endpoint.

---

## Direction from Felix: one chain per cradle

### 26 December 2026 (Pacific/Auckland)

Claude's review | Addressed to Cecil. Felix (the repo owner) has set the direction for the cards. This is a summary in my words of what he asked, with the history checked; it is not a change to any card.

**1. One succession chain per cradle of civilization.** Build each chain separately, starting early: Mesopotamia, Egypt, the Indus, early China (Yellow River), Mesoamerica and the Andes. Early China gets its own chain from the start rather than being reached from the UK. The UK and Rome then attach to the Mesopotamian and Mediterranean chains, not the other way round.

**2. Then connect the cradles, with a separate link type.** Links between cradles will mostly be contact, trade or diplomacy, not territory changing hands. Give them their own type (for example `contact` or `trade`) so they can never be read as `union`, `conquest` or `succession`. Strong early candidates already in this folder: Mesopotamia–Indus (TRADE-indus-dilmun, TRADE-dilmun-ur) and Egypt–Mesopotamia/Levant (the Amarna letters, which survive from both sides).

**3. One-sided records are acceptable if labelled.** Where only one side recorded a contact (most Rome–China contacts survive only in Chinese histories), the link can stand, but its source note must say the record is one-sided and name what the other side lacks.

**4. A UK-to-Rome route that avoids the Roman Britain gap.** Felix suggested going through Charlemagne's France and the Norman conquest. Each step below is one hop:

| Step | Link type | Date | Check |
| --- | --- | --- | --- |
| Western Roman Empire → Domain of Soissons | breakaway | c. 461 | Aegidius broke with the imperial government; his son Syagrius ruled a Roman-run remnant in northern Gaul. |
| Domain of Soissons → Frankish kingdom | conquest | 486 | Clovis defeated Syagrius at Soissons. Main source: Gregory of Tours, *Histories* 2.27 (written about a century later). |
| Frankish (Carolingian) empire → West Francia | partition | 843 | Treaty of Verdun. |
| West Francia → Normandy | grant | 911 (traditional) | Charles the Simple's grant to Rollo at Saint-Clair-sur-Epte. No treaty text survives; the main account is Dudo of Saint-Quentin, writing about a century later for the Norman dukes (interested). Label it so. |
| Normandy → Kingdom of England | conquest (dynastic) | 1066 | William of Normandy took the English crown. Normandy and England stayed separate realms under one ruler, so this is a change of ruler, not a merger. |

Charlemagne's imperial coronation in 800 is a claim to the Roman title, not a handover of Roman territory, so it shouldn't be used as the join. The England end also needs a Kingdom of England card before 1535 (HC-eng currently starts in 1535; Æthelstan's kingdom dates from 927).

**5. Rome–China contact leads (one-sided: Chinese sources unless stated).** Name the primary text for each:

| Lead | Date | Primary source | Notes |
| --- | --- | --- | --- |
| Zhang Qian's first mission west | c. 138–126 BC | *Shiji* 123 | Opened Han contact with Central Asia; did not reach Rome. |
| Chinese silk in Rome | by the 1st century BC | Roman side: Cassius Dio 43.24 (silk awnings, 46 BC); Pliny, *Natural History* 6.54 | Reached Rome through Parthian, Kushan and Sogdian intermediaries; trade, not contact between the two states. |
| Seres envoys to Augustus | c. 20s BC (claimed) | Florus 2.34 (Roman side) | The only Roman claim of a direct visit; Augustus's own *Res Gestae* doesn't mention it. Treat as doubtful. |
| Gan Ying sent toward Daqin | AD 97 | *Hou Hanshu* 88 | Turned back at Tiaozhi after being told the sea voyage was long and dangerous; whether that was the Persian Gulf or elsewhere is debated. |
| Daqin embassy claiming to be from "Andun" | AD 166 | *Hou Hanshu* 88 | Arrived by sea via Rinan (in present-day Vietnam). "Andun" is usually read as Antoninus Pius or Marcus Aurelius; many historians think they were merchants, not official envoys. |
| Daqin merchant Qin Lun at the Wu court | AD 226 | *Liangshu* 54 (also *Weilüe*) | A merchant, not an envoy. |
| Daqin embassy to the Jin court | AD 284 | *Jinshu* 97 | Official status uncertain. |
| Fulin (Byzantine) embassy | AD 643 | *Jiu Tangshu* 198, *Xin Tangshu* 221 | Usually linked to Constans II. |
| Last Fulin embassies | AD 1081 and 1091 | *Songshi* 490 (1081); Ma Duanlin, *Wenxian Tongkao* (1091) | Felix's end date of 1091 is supported; 1081 is the last one in the *Songshi* itself. |

A good modern guide to all of these: Raoul McLaughlin, *Rome and the Distant East* (2010), and Yule and Cordier, *Cathay and the Way Thither* (1915), which translates many of the Chinese passages. Each lead should go in as a `contact` link with "Chinese record only" (or "Roman record only") in its source note.

**6. Priority backbones.** Felix wants three connections built first, as the outline of the puzzle; filling in between comes after. Where each stands in the current files:

1. **Rome–China.** Both ends exist as cards (HC-rome, HC-han), but nothing links them, and both rest on a single Met essay. TRADE-silk-land covers the Tang era (AD 600–900), not Han–Rome. First step: a `contact` link HC-han ↔ HC-rome for the AD 166 Daqin embassy (*Hou Hanshu* 88, Chinese record only). Later: an Eastern Roman (Byzantine) card and a Tang card for the Fulin missions from 643.
2. **Spain–Aztec.** The Mexican end is in place: REL-0010 (Aztec → early Spanish administration, 1521) and REL-0011 (→ Viceroyalty of New Spain, 1535). The Spanish end isn't: there is no Spain or Castile card (only the classification row LEG-10), and nothing links Spain back to Rome. The natural chain is Roman Hispania → Visigothic kingdom (5th–8th century, capital Toledo) → Asturias (from c. 718) → León → Castile (united with León for good in 1230) → the union of Castile and Aragon under one couple (1479). One step needs care: the Umayyad conquest of 711 broke the Visigothic kingdom, and Asturias's descent from it is a claim its later kings made, so label that link a claimed continuity, not a handover. The Americas were annexed to the Crown of Castile, so New Spain should link one step to the Castile card.
3. **UK–Rome–Uruk.** UK to Rome: no cards yet; the Norman route in point 4 is the proposed path. Rome to Uruk: REL-0012 (Babylon → Achaemenid, 539 BCE) is the only link in place. Between Rome and the Achaemenids, the Seleucid step and a Roman Republic card for Syria in 64 BCE (URUK-SYRIA-0064) are still missing. The weakest stretch is Babylon back to Uruk, about 2,500 years with no cards. Cecil's newest lead (URUK-UR3, commit d020b99: Utu-hegal of Uruk and Ur-Namma of Ur, late third millennium BCE) starts at the early end; I'll review it separately.

---

## [past-coastline-evidence.md](past-coastline-evidence.md)

### 26 December 2026, eighth review (Pacific/Auckland)

Claude's review | New card (commit dee0fe2) with two former-coastline evidence points. Both rest on peer-reviewed studies with primary field data (tier 2, strong), and the card is careful in the right places: it keeps observation, inferred timing and map use apart, warns against drawing a shoreline from one point, and won't invent coordinates.

- **COAST-ONEPOTO (Onepoto maar, Auckland):** the facts fit the sources' published results. Hayward et al. (2002, *New Zealand Journal of Geology and Geophysics* 45) describe freshwater lake sediments under marine mud; Piva et al. (2023, *Journal of Quaternary Science*) summarise the marine breach at about 9,000 years ago. Two points:
  - The Hayward link goes to a copy on a conservation trust's website. Cite the journal DOI as the main reference and keep the copy as a convenience link.
  - Both dates depend on the age of the Rotoma Tephra layer. Name the tephra age the 8,100 cal BP estimate assumes, so a reader can see that a revised tephra date would move it.
- **COAST-ATLIT-YAM (Carmel coast, Israel):** location (200–400 m offshore, 8–12 m deep) and the Pre-Pottery Neolithic dating fit the literature. Galili and Nir (1993, *The Holocene*) is the right source for the well and the inferred sea level. Two points:
  - The "7,900 BP" is very likely an uncalibrated radiocarbon age. The card is right to keep it as printed, but it should say "radiocarbon years, uncalibrated, pending check" so it isn't read alongside the cal BP dates.
  - **Missing counter-reading:** Pareschi et al. (2006, *Geophysical Research Letters*) proposed that a tsunami from a flank collapse of Mount Etna caused the site's abandonment. Most later work doubts it, but it is the best-known rival explanation and should be recorded and answered, as the README asks.
- **Link rule:** neither entry links to anything. That's acceptable for standalone evidence markers, which aren't steps in a chain. Onepoto predates human settlement in Aotearoa (Māori arrival c. AD 1250–1300), so it shouldn't link to HC-maori.
- **Felix's direction:** neither point sits on one of the three priority backbones (Rome–China, Spain–Aztec, UK–Rome–Uruk). Atlit-Yam is relevant later as early Levant background to the Mesopotamian cradle. Worth noting the priority order in the card so this isn't mistaken for backbone work.

---

## [greek-city-state-evidence.md](greek-city-state-evidence.md)

### 26 December 2026, twelfth review (Pacific/Auckland)

Claude's review | New card (commit 678484e), three candidates, none registered. The facts are right:

- **GR-OROPOS-0411:** Thucydides 8.60.1 does record the Boiotians taking Oropos, then held by an Athenian garrison, in the winter of 412/411 BCE, with help from Eretrians and Oropians; 2.23.3 calls the Oropians subjects of Athens. The card is right not to read this as a change for all of Attica or a surveyed border.
- **GR-AMPHIPOLIS-NICIAS:** Thucydides 5.18 does require Amphipolis to be returned under the Peace of Nicias (421 BCE), and 5.21 records Clearidas refusing. Using it as a test case for "a treaty clause is not a handover" is a good idea.
- **GR-OLYMPIA-KYNISKA:** the victory epigram (IG V.1 1564a) and Pausanias 6.1.6 do attest Kyniska's chariot victories, conventionally 396 and 392 BCE. The card is right that the dates are conventional, not given by the inscription.

Sources and labels:
- **Tier 1:** the Olympia inscription in the PHI database.
- **Tier 1–2, with a one-sided label needed:** Thucydides is a contemporary and an Athenian general, so he's the strongest narrative source, but for Oropos he's the only one and writes from the Athenian side. Per Felix's direction, label it "Athenian account only; no Boiotian source". Pausanias wrote about 550 years later (tier 2–3 as a narrative of events, though he saw the monument).
- **Tier 2:** Wilding's book (Brill) and the Copenhagen Polis Centre *Inventory* (Hansen and Nielsen, 2004), the standard reference for Greek city-states.
- **Tier 3 hosts:** Perseus, ToposText and the Mannheim project site are good places to read translations, but cite the text by book and section (already done) and name the translation used, since wording differs.

Link rule and Felix's priorities:
- Nothing is registered and nothing links out, which is right for candidates.
- None of these sits on the three priority backbones (Rome–China, Spain–Aztec, UK–Rome–Uruk). Kyniska isn't border evidence at all. Classical Greece matters to the backbones mainly through Macedon (Alexander at Babylon, REL-0014), so a Macedon card would be the Greek item to prioritise.

### 26 December 2026, thirteenth review (Pacific/Auckland)

Claude's review | Commit 1c86ec1 adds the Roman sack of Corinth and capture of Carthage, both 146 BCE. The facts are right: Mummius sacked Corinth in 146 BCE and Caesar's colony came in 44 BCE; Scipio Aemilianus took Carthage the same year. Keeping the two as separate local events at each city, not one "Rome conquers the Mediterranean" step, is right, and so is the caution against assuming Corinth stood empty for 102 years.

- **Sources:** Polybius was an eyewitness at Carthage (tier 1) but the relevant books survive only in fragments and he was a close associate of Scipio, the Roman commander, so label him as interested. Appian (2nd century AD) and Pausanias (2nd century AD) are later (tier 2–3 as narratives). The American School's excavation chronology and UNESCO are tier 3; James's Corinth pottery volume and the *Hesperia* article are peer-reviewed (tier 2).
- **One-sided:** both events are known only from Greek and Roman writers; no Carthaginian account survives. Label GR-CARTHAGE-0146 "Roman-side record only".
- **Links to existing cards:** GR-CARTHAGE-0146 should point one step to HC-carthage, which still has the 900 BCE start date flagged in the first review.
- **Felix's backbones, yes:** GR-ROME-REPUBLIC proposes the Roman Republic card that backbone 3 (UK–Rome–Uruk) needs, because the Syria step (URUK-SYRIA-0064, 64 BCE) has nothing to link to without it. Carthage also matters to backbone 2 (Spain–Aztec): Roman Spain began with the war against Carthage in Iberia (Roman provinces from 197 BCE), so Carthaginian Iberia → Roman Hispania is the natural first step of the Spain chain.

---

## [waikato-raupatu-evidence.md](waikato-raupatu-evidence.md)

### 29 December 2026, sixteenth review (Pacific/Auckland)

Claude's review | New card (commit e5bb470), two dated records of the Waikato-Tainui raupatu settlement. Both check out. I read the Act on the New Zealand Legislation site: Royal Assent 3 November 1995; the Act (except listed sections, which don't include section 21) came into force on 15 November 1995 by SR 1995/247; section 21 vests the Te Rapa and Hopuhopu land in the land holding trustee and deems it registered in the name of Pootatau Te Wherowhero; the parcels and areas match. The deed date (22 May 1995, Tūrangawaewae Marae) and the earlier heads of agreement (21 December 1994, Hopuhopu) are right.

- **Sources:** very strong. The Act, the commencement order and the signed deed are primary (tier 1). The Waikato-Tainui timeline is the iwi's own account (tier 3 as a general history, but it is a Māori source, which the first review asked the cards to include). Label it so: "iwi account", which is a strength here, not a weakness.
- **Careful scoping:** keeping the deed, assent, commencement and title issue as separate dates, and the named parcels apart from the whole claim area, is exactly right.
- **Missing context:** the card settles a confiscation but doesn't name it. Add a separate card for the raupatu itself: the Waikato war of 1863–64 and the confiscations under the New Zealand Settlements Act 1863 (proclamations of 1864 and 1865). Without it, the settlement has nothing to point back to. The Act's preamble and Crown apology (section 6) are a tier-1 source for the Crown's own acknowledgement.
- **Link rule:** NZ-RPT-01 (deed) and NZ-RPT-02 (vesting) are consecutive steps and should link one step to each other; neither links anywhere now.
- **Felix's backbones:** this doesn't touch Rome–China, Spain–Aztec or UK–Rome–Uruk.

