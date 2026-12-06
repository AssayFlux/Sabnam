# SABNAM — Bibliography Verification and Source Map

**Version:** v0.1.0 publication preparation  
**Audit date:** 2026-12-06  
**Status:** primary-source spot-check completed for core oloid references; venue-specific copyedit remains.

## 1. Verification policy

Each source must support a specific mathematical claim, prior-art boundary or computational method. Prefer publisher/journal pages, DOI landing pages, author-hosted primary PDFs, arXiv records and authoritative bibliographic databases. Search snippets and secondary aggregators are discovery aids, not final authority. A source's existence does not mean every SABNAM equation has been independently checked against it.

## 2. Core oloid sources

| Source | Verified locator | Used for | Decision |
|---|---|---|---|
| Dirnböck & Stachel (1997) | *Journal for Geometry and Graphics*, 1(2), 105–118. Primary PDF: https://www.heldermann-verlag.de/jgg/jgg01_05/jgg0113.pdf | Oloid definition, development and rolling geometry | Primary source located; geometry/rolling are prior art |
| Kuleshov et al. (2011) | *Russian Journal of Nonlinear Dynamics*, 7(4), 825–835. DOI: https://doi.org/10.20537/nd1104006 | Horizontal-plane motion, no-slip integrability and contact trajectories | Journal/DOI metadata verified; direct prior art |
| Kuleshov et al. (2011), ENOC | “Motion of the Oloid-toy,” ENOC 2011 proceedings; accessible PDF: https://istina.fnkcrr.ru/download/9649068/1uYAqh%3AwJXo4KRDp1SghqmJAA6senpAi1HbTWGC91raWUhBqMo/ | Qualitative reduced-speed waveform context | Use only qualitatively until initial conditions and full proceedings metadata are confirmed |
| Huisman (2026) | “The moment of inertia tensor of an oloid,” arXiv:2603.15145, https://arxiv.org/abs/2603.15145 | Homogeneous-solid inertia tensor used by one model | Attribute tensor to Huisman; not SABNAM-original |
| Sobolev et al. (2023) | *Nature*, 620, 310–315. DOI: https://doi.org/10.1038/s41586-023-06306-y | Contemporary trajectoid/path-designed rolling-body context | Publisher and PubMed metadata confirm authorship, issue/pages and DOI |

## 3. Standard mathematical references

| Source | Relevant material | Boundary |
|---|---|---|
| Hall (2015), *Lie Groups, Lie Algebras, and Representations*, 2nd ed., Springer | Lie groups, Lie algebras, representations, SU(2) | Standard representation theory |
| Lynch & Park (2017), *Modern Robotics*, Cambridge University Press | SE(3), twists, rigid-body kinematics | Standard spatial twist and point velocity |
| Lee (2012), *Introduction to Smooth Manifolds*, 2nd ed., Springer | Smooth manifolds and differential geometry | General background |
| Rockafellar (1970), *Convex Analysis*, Princeton University Press | Convex sets and support functions | General convex analysis |
| Hairer, Nørsett & Wanner (1993), *Solving Ordinary Differential Equations I*, 2nd revised ed., Springer | Runge–Kutta and convergence theory | Numerical method background |
| Cottle, Pang & Stone (1992), *The Linear Complementarity Problem*, Academic Press | LCP theory and algorithms | Does not prove a general frictional contact solver |
| Kelly & Murray (1995), “Geometric phases and robotic locomotion,” *Journal of Robotic Systems*, 12(6), 417–431. DOI: 10.1002/rob.4620120607 | Connections, geometric phase, constrained locomotion | Prior art for holonomy/reconstruction |
| Montgomery (1991), “How much does the rigid body rotate? A Berry's phase from the 18th century,” *American Journal of Physics*, 59(5), 394–398. DOI: 10.1119/1.16514 | Geometric phase in rigid-body rotation | Prior art for phase/holonomy |

## 4. Claim-to-source map

- Oloid definition/development: Dirnböck–Stachel (1997).
- Horizontal-plane oloid no-slip/contact curves: Kuleshov et al. (2011); exact conventions still require equation-by-equation comparison.
- Homogeneous-solid oloid inertia: Huisman (2026), arXiv:2603.15145.
- General rolling-body path design: Sobolev et al. (2023).
- Spatial twists and rigid-body point velocity: Lynch–Park (2017).
- SU(2), Lie algebra and representations: Hall (2015).
- Convex support arguments: Rockafellar (1970).
- Geometric phase and reconstruction: Kelly–Murray (1995), Montgomery (1991).
- ODE integration: Hairer–Nørsett–Wanner (1993).
- Finite LCP framework: Cottle–Pang–Stone (1992).

## 5. Remaining bibliography work

1. This is a targeted audit, not a systematic review of all languages, proceedings, theses, patents or preprints.
2. Confirm exact ENOC proceedings pagination and initial-condition data before claiming quantitative reproduction of its waveform.
3. Check publisher ISBNs/DOIs for standard books during journal-style copyedit.
4. Perform line-by-line theorem/equation comparison with primary sources.
5. Check every manuscript citation is present and used; remove unused entries.
6. No reference list or DOI constitutes independent proof review.

## 6. Primary records consulted

- Dirnböck & Stachel PDF: https://www.heldermann-verlag.de/jgg/jgg01_05/jgg0113.pdf
- Kuleshov et al. journal page: https://nd.ics.org.ru/nd1104006/
- Kuleshov et al. MathNet record: https://www.mathnet.ru/php/archive.phtml?jrnid=nd&option_lang=eng&paperid=294&wshow=paper
- Huisman arXiv: https://arxiv.org/abs/2603.15145
- Sobolev et al. Nature: https://www.nature.com/articles/s41586-023-06306-y
- Sobolev et al. PubMed: https://pubmed.ncbi.nlm.nih.gov/37558849/
- Kelly & Murray DOI: https://doi.org/10.1002/rob.4620120607
- Montgomery DOI: https://doi.org/10.1119/1.16514


## Vancouver citation-order remediation — revision branch 2026-12-06

A semantic audit of the tagged manuscript found that the earlier automated 1–12 sequence check was insufficient: several numbers referred to the wrong bibliography records. The manuscript and standalone Vancouver list have now been corrected on `Publication/Mathmatics-Foundation/v0.1.1` using order of first citation:

| Number | Source | Manuscript use |
|---:|---|---|
| 1 | Dirnböck & Stachel (1997) | Oloid development and rolling background |
| 2 | Kuleshov et al. (2011) | Horizontal-plane rolling, contact parameterization and segment length |
| 3 | Sobolev et al. (2023) | Solid-body trajectoid context |
| 4 | Lynch & Park (2017) | SE(3), spatial twists and rigid-body kinematics |
| 5 | Rockafellar (1970) | Convex hull/support-function argument |
| 6 | Huisman (2026) | Homogeneous-solid oloid inertia attribution |
| 7 | Cottle, Pang & Stone (1992) | Finite-dimensional LCP framework |
| 8 | Stewart & Trinkle (1996) | Related rigid-body impact/friction formulation; not a proof of SABNAM solver properties |
| 9 | Hall (2015) | Lie groups, SU(2) and representation theory |
| 10 | Lee (2012) | Degree/winding background |
| 11 | Kelly & Murray (1995) | Geometric phase and locomotion context |
| 12 | Hairer, Nørsett & Wanner (1993) | ODE integration and numerical convergence background |

The BibTeX source records are retained with their stable keys but reordered to match the Vancouver citation sequence. This is a semantic mapping correction, not an independent verification of every formula against its primary source. Publisher/primary-record verification, DOI resolution, and equation-by-equation prior-art comparison remain editorial gates. The revised manuscript uses every reference in the stated role; re-run automated citation extraction and manual review before deposit.


## Primary-record metadata checks — 2026-12-06

The following records were checked against publisher or primary-host metadata during remediation:

- Dirnböck and Stachel: original journal PDF gives *Journal for Geometry and Graphics*, 1 (1997), no. 2, pp. 105–118; https://www.heldermann-verlag.de/jgg/jgg01_05/jgg0113.pdf.
- Kuleshov et al.: journal page confirms title, authors, 2011, volume 7, no. 4, pp. 825–835 and DOI 10.20537/nd1104006; https://nd.ics.org.ru/nd1104006/.
- Sobolev et al.: Nature publisher record confirms author list, volume 620, pp. 310–315, 2023 and DOI 10.1038/s41586-023-06306-y; https://www.nature.com/articles/s41586-023-06306-y.
- Huisman: arXiv record confirms title, Sander G. Huisman, identifier arXiv:2603.15145 and first submission date 16 March 2026; https://arxiv.org/abs/2603.15145. The Vancouver date was corrected from 17 to 16 March.
- Lynch and Park: Cambridge University Press title page/preview confirms title, authors, 2017 and ISBN 9781107156302; https://www.cambridge.org/ and https://api.pageplace.de/preview/DT0400.9781108515658_A30632538/preview-9781108515658_A30632538.pdf.
- Rockafellar: Princeton University Press record confirms author, title and 1970 copyright; https://press.princeton.edu/books/paperback/9780691015866/convex-analysis.
- Cottle, Pang and Stone: Elsevier confirms the 1992 Academic Press first edition and authors; https://shop.elsevier.com/books/the-linear-complementarity-problem/cottle/978-0-12-192350-1.
- Stewart and Trinkle: DOI landing record confirms title and first-publication date 15 August 1996; https://doi.org/10.1002/(SICI)1097-0207(19960815)39:15<2673::AID-NME972>3.0.CO;2-I.
- Hall: Springer confirms second edition, author, 2015 and DOI 10.1007/978-3-319-13467-3; https://link.springer.com/book/10.1007/978-3-319-13467-3.
- Lee: Springer confirms second edition, author, 2012 and DOI 10.1007/978-1-4419-9982-5; https://link.springer.com/book/10.1007/978-1-4419-9982-5.
- Kelly and Murray: Wiley confirms authors, journal, volume 12, issue 6, pages 417–431, June 1995 and DOI 10.1002/rob.4620120607; https://onlinelibrary.wiley.com/doi/10.1002/rob.4620120607.
- Hairer, Wanner and Nørsett: Springer confirms author order, 1993 copyright, second edition and DOI 10.1007/978-3-540-78862-1; https://link.springer.com/book/10.1007/978-3-540-78862-1. The author order in the Vancouver and BibTeX records was corrected.

These checks verify bibliographic metadata and source identity, not that each manuscript equation is correctly derived from or faithfully reproduced from those works. ISBNs/DOIs were added where publisher metadata was available. A final reference-style copyedit and equation-by-equation source comparison remain necessary.
