# Existing calibration cases: evidence classification

The five entries in `cldf/tests.csv` are a heterogeneous diagnostic set, not five interchangeable contact-positive controls. This classification is based on published and archival descriptions; it does not adjudicate individual loanwords.

| Test | Classification | Evidence basis | Result |
|---|---|---|---|
| Mobilian Jargon–Choctaw | Pidgin/lexifier diagnostic | Mobilian Jargon is described as a Muskogean-based pidgin and interlingual medium among diverse Southeastern communities. This is a contact-language diagnostic, not a simple inventory of loans from Choctaw alone. | Detected; 37 concepts |
| Mikasuki–Creek | Inheritance diagnostic | Both are Muskogean languages. This checks whether the method recognizes a strong same-family lexical signal; it is not an independent contact-positive control. | Detected; 95 concepts |
| Koasati–Alabama | Inheritance diagnostic | Both are related Muskogean languages. This is another inheritance diagnostic, not a contact-sensitivity control. | Detected; 95 concepts |
| Yuchi–Creek | Contact-context stress test | Yuchi communities were historically associated with Creek-speaking towns and later relocated alongside Creek neighbors. The cited evidence establishes sustained contact context, not a gold-standard set of Yuchi-to-Creek lexical loans. | Not detected; 33 concepts |
| Natchez–Creek | Contact-context stress test | Haas's Natchez consultants spoke Creek, which served as an intermediary language; archival records also describe Natchez notes and loan translations made after Creek. This establishes a contact context, not a fully adjudicated list of lexical loans for this exact test. | Not detected; 38 concepts |

## Sources

- Drechsel, Emanuel J. 1997. *Mobilian Jargon: Linguistic and Sociohistorical Aspects of a Native American Pidgin*. Oxford University Press. [Publisher record](https://academic.oup.com/book/48552). Describes Mobilian Jargon as a Muskogean-based pidgin and an interlingual medium across linguistically diverse Southeastern groups.
- Martin, Jack. 2011/2023. [“Muskogean Languages,” Oxford Bibliographies](https://academic.oup.com/reference/62381/reference-article-abstract/571485984). Summarizes the Muskogean family and identifies Mikasuki/Hitchiti, Creek, Alabama and Koasati within it.
- Jackson, Jason Baird. 2010. [“Yuchi (Euchee),” Encyclopedia of Oklahoma History and Culture](https://www.okhistory.org/publications/enc/entry?entry=YU001). Describes Yuchi's historical association with Creek-speaking towns and relocation with Creek neighbors, while emphasizing that Yuchi remains a distinct language.
- American Philosophical Society. [Mary R. Haas Papers: Natchez materials](https://indigenousguide.amphilsoc.org/search?f%5B0%5D=guide_contributor_content_title%3AHaas%2C+Mary+R.+%28Mary+Rosamond%29%2C+1910-1996&f%5B1%5D=guide_language_content_title%3ANatchez). Describes Natchez consultants Watt Sam and Nancy Raven as Creek speakers and Creek as their dominant intermediary language with English.
- Smithsonian National Anthropological Archives. [MS 1997-a, Pike's Natchez vocabulary with Creek and other language equivalents](https://collections.si.edu/search/results.htm?fq=-culture%3A%22Native+Americans%22&q=%22Creek+language%22). The catalog describes Natchez notes including material “made after the Creek language” and notes on loan translations and sound affinities.

## Interpretation

The aggregate 3/5 detection fraction is descriptive only. Two cases are inheritance checks, one is a pidgin/lexifier case, and two are contact-context stress tests whose status as gold-standard lexical-borrowing positives has not been established here. Therefore, neither sensitivity nor specificity can be estimated from this panel. Do not tune thresholds on these same five cases and then present them as independent validation.

The next benchmark must separately assemble source-adjudicated lexical-contact positives, defensible negatives and unresolved cases, with development and held-out test sets split by language pair.
