# Pangram text collection

Collected on 2026-12-02 using curl and the Python 3 standard library. No packages were installed and no Pangram or paid API was called.

## Hearthwork and guide fetches

- `https://hearthwork.u-dont-exist.com/` redirected to `https://ibogaqueen.substack.com/p/hearthwork-an-integrated-peer-counseling?triedRedirect=true` and returned HTTP 200. The post extraction uses `available-content → body markup`. It contains 8 h1 headings, 15 h2 headings, 102 paragraphs, 2 list items and 1 blockquote. Paragraphs inside a list item or blockquote are represented once under the enclosing block. The 13 links include two image links with empty link text. Subscribe and share controls, heading-anchor controls, footers and comments are outside the extraction.
- `https://hearthwork.tiiny.site/` returned HTTP 404. Response title: **404 | tiiny.host - The simplest way to host & share your project**. First heading: **404**.
- `https://coffee-hetti-13.tiiny.site/` returned HTTP 404. Response title: **404 | tiiny.host - The simplest way to host & share your project**. First heading: **404**.
- Both guide HTML files contain the raw Tiiny error responses. Both `/index.html` checks also returned HTTP 404. The responses contain no iframes or guide text, so both guide block lists are empty.
- The live post links twice to the original Hearthwork redirect URL. It contains no links to either requested Tiiny URL or to any other page matching the specified host rules after the community and innerchild exclusions. Its two manual links now use `innerself.love`, for groups and pairs respectively. Those pages were outside the requested guide fetches.

## Research sources

Europe PMC searches used `OPEN_ACCESS:y AND FIRST_PDATE:[2012-01-01 TO 2019-12-31]` with field and journal terms, `format=json`, and `resultType=core`. The search core records report `isOpenAccess: Y` and `license: cc by` for all five selected articles. Excerpts come from single body paragraphs in each record’s `https://www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML` response. Inline citation text is retained as encoded in the XML.

| Field | PMCID | Year | Journal | Title | Introduction words | Discussion words |
| --- | --- | ---: | --- | --- | ---: | ---: |
| Psychology | PMC6905613 | 2019 | PLoS ONE | Measuring individual differences in cognitive abilities in the lab and on the web. | 117 | 191 |
| Neuroscience | PMC6286128 | 2018 | eLife | Spatial sampling in human visual cortex is modulated by both spatial and feature-based attention. | 102 | 131 |
| Clinical medicine | PMC4355974 | 2015 | BMC Pulmonary Medicine | Evaluation of a web-based asthma self-management system: a randomised controlled pilot trial. | 114 | 192 |
| Ecology | PMC6908676 | 2019 | Nature Communications | The productivity-biodiversity relationship varies across diversity dimensions. | 103 | 148 |
| Public health | PMC4033002 | 2014 | Frontiers in Public Health | The built environment predicts observed physical activity. | 104 | 103 |

The clinical article displays **Background** on the section Europe PMC’s XML labels `sec-type="introduction"`. That source section is recorded as `Introduction` in the JSON. Some additional candidate XML requests timed out. The five selected full-text responses were retrieved and parsed.

## Stack Exchange sources

The public Stack Exchange API returned 50 answers per site for the specified `/2.3/answers` query. It returned no backoff values. The excerpt set contains 20 answers from 20 distinct network accounts. All selected answers were created before 2021 and have no API-reported edits from 2021 onward. API license labels match the requested creation-date rule for all selected records. Display names are those returned by the API. Dates use UTC.

| API site | Answers | Words |
| --- | ---: | ---: |
| buddhism | 4 | 366 |
| parenting | 4 | 399 |
| health | 4 | 298 |
| psychology | 4 | 394 |
| interpersonal | 4 | 290 |

The direct website checks for a Health answer and a Psychology & Neuroscience answer returned HTTP 403 from this environment. For Health, the requested `health.stackexchange.com` link first redirected to `medicalsciences.stackexchange.com`. Both API responses contained the answer bodies. The JSON preserves the requested link format.

## Output counts and SHA-256

Word counts use whitespace-delimited tokens. JSON counts use each record’s `text` field, including link labels for the link list. Raw HTML counts use body text with scripts, styles, template contents and noscript omitted, so the raw and extracted HTML counts cover different text. The two raw guide counts describe only the 404 response text. Hashes cover the exact saved bytes.

| Output | Count | Words | SHA-256 |
| --- | ---: | ---: | --- |
| `hearthwork-post.html` | 1 HTML response | 6443 | `95ac96c3b2ae5f90805fa4767a0db63e35e8ee2855873ad6a449a8661e3554d3` |
| `hearthwork-post.json` | 128 blocks | 6341 | `b6685b9417370ece17a051005eb8c25d2a5e7e166ed96e82084090769ec94518` |
| `hearthwork-post-links.json` | 13 links | 38 | `82e643b08b95899c49ca2779da869263b3bc889ce24f6bf5971b213827f28c85` |
| `guide-hearthwork-tiiny.html` | 1 HTTP 404 response | 33 | `adf8c32336d76c90197d4ec050b4dbedf9d0951f397c1e076c7181122dd04462` |
| `guide-hearthwork-tiiny.json` | 0 guide blocks | 0 | `37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570` |
| `guide-coffee-hetti.html` | 1 HTTP 404 response | 33 | `adf8c32336d76c90197d4ec050b4dbedf9d0951f397c1e076c7181122dd04462` |
| `guide-coffee-hetti.json` | 0 guide blocks | 0 | `37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570` |
| `research-paragraphs.json` | 10 paragraphs | 1305 | `82b93f071e6102b25f64f4dbb5278a77943bbe8ef0b3390609d775b499da70b7` |
| `se-paragraphs.json` | 20 paragraphs | 1747 | `3fbf47923225cd62d41491d0f28e4ea63abb44b621679894b3d33c1b0507c693` |
| `REPORT.md` | 1 report | 878 | See `REPORT.md.sha256` |

The detached checksum lists the SHA-256 of the final report so the report does not have to include its own digest.
