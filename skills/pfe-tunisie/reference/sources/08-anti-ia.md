# 08 — Markers of AI-generated writing, detectors, and generative-AI policy for Tunisian PFE reports

Research date: 2026-12-19. Goal: make the PFE skill write **authentic, specific academic prose** that a jury reads as the student's own report, and **state its AI use** in the way current Tunisian rules ask.

**Framing.** The student does the project: the internship, the code, the measurements and the design decisions. The skill helps write it up. The aim is not to hide AI use. The Tunisian national charter (§5) *requires* declaring non-trivial AI use, and the skill must emit that declaration. The aim is that the text does not carry the generic, interchangeable prose the markers below describe. Most of these markers are also *bad academic writing*: vague emphasis, empty triads, padding and summaries of nothing. Removing them makes the report better on its own merits.

## How to read this file

Same tags as `01-school-guides.md`:

- **[P]**: primary and verified. I fetched or downloaded the source and read the text myself.
- **[S]**: second-hand. This covers a search snippet, a press or blog write-up, or a vendor claim I could not check independently.
- **[C]**: community list. These come from a GitHub skill or a blog, with no measurement behind them. Use them as candidates, not as evidence.

"Ratio" means how much more often a word appears in AI or post-ChatGPT text than in the human baseline, as reported by the source.

---

## (a) Lexical markers, ranked by strength of signal

### Ranking logic

1. **Tier 0, unambiguous artefacts.** Chatbot leftovers no human report contains. Any hit is a hard failure.
2. **Tier 1, measured high-ratio words.** Peer-reviewed or preprint corpus studies with ratios of about 10× or more.
3. **Tier 2, multi-source lists.** Words named by several independent observers, or measured at lower ratios.
4. **Tier 3, weak or contested.** Signs that only matter when many co-occur. The Wikipedia guide is explicit: "Co-occurrence matters more than any single word" [P].

### EN: Tier 0 (artefacts)

| Pattern | Source |
|---|---|
| "As an AI language model", "as a large language model" | Wikipedia:Signs of AI writing, *Prompt refusals* [P] |
| "as of my last knowledge update", "Up to my last training update" | Wikipedia, *Knowledge-cutoff statements* [P] |
| "Certainly!", "Of course!", "You're absolutely right!", "I hope this helps", "let me know", "Would you like…", "is there anything else" | Wikipedia, *Collaborative communication* [P] |
| "Certainly! Here's" (0 vs 94 per 10k words, 70×), "Sure! Here's a" (18×), "Here's what you need to know" (11×), "I'd be happy to" (5×) | Pangram, *9 signes révélateurs* [S, vendor data] |
| `:contentReference[oaicite:N]`, `utm_source=chatgpt.com` in links | Wikipedia, *Markup* and *Citations* ("unambiguous indicator") [P] |
| Placeholder text: `[Insert date]`, `[URL]`, `[Nom de l'entreprise]` | Wikipedia, *Phrasal templates and placeholder text* [P] |

### EN: Tier 1 (measured)

| Word | Ratio / effect | Source |
|---|---|---|
| **delves** | r = 28.0 | Kobak et al., *Delving into LLM-assisted writing in biomedical publications through excess vocabulary* (arXiv 2406.07016 v5; 14M PubMed abstracts 2010–2024) [P] |
| **underscores** | r = 13.8 | Kobak et al. [P] |
| **showcasing** | r = 10.7 | Kobak et al. [P] |
| potential, findings, crucial | excess gap δ = 0.052, 0.041, 0.037 (common words, so measured as a gap, not a ratio) | Kobak et al. [P] |
| Common excess set: across, additionally, comprehensive, crucial, enhancing, exhibited, insights, notably, particularly, within | used for the ≥13.5 % lower-bound estimate of LLM-processed 2024 abstracts | Kobak et al. [P] |
| intricate, meticulously | among the 291 rare excess words (Fig. S6) | Kobak et al. [P] |
| **meticulous** | 34.7× (ICLR 2024 peer reviews) | Liang et al. 2024, *Monitoring AI-Modified Content at Scale* (arXiv 2403.07183), Fig. 1 [P] |
| **intricate** | 11.2× | Liang et al. 2024 [P] |
| **commendable** | 9.8× | Liang et al. 2024 [P] |
| commendable, innovative, comprehensive | reported as over-used adjectives | The Register's write-up of Liang et al. [S] |
| **tapestry**, **camaraderie** | about 150× (ChatGPT) | Reinhart et al., *Do LLMs write like humans?*, PNAS 2025 (arXiv 2410.16107), per CMU coverage [S] |

Kobak et al.: of the 379 excess *style* words in 2024, **66 % are verbs and 14 % adjectives** [P]. The signal therefore sits in verbs (delve, underscore, showcase, highlight, enhance, foster), not only in fancy adjectives.

### EN: Tier 2 (Wikipedia "AI vocabulary" by model era) [P]

- **2023 to mid-2024 (GPT-4):** Additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate/intricacies, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant.
- **Mid-2024 to mid-2025 (GPT-4o):** align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant.
- **Mid-2025 to mid-2026 (GPT-5):** emphasizing, enhance, highlighting, showcasing.
- **Mid-2026 onward:** challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally. The page adds "more periods and commas and sentences of roughly 8–20 words". This matters: the newest models have moved away from the old tells, so a lint list built only on 2023 words will age badly.
- **Other:** deep dive, highlight (verb), landscape (abstract noun), robust, showcase, testament, underscore.
- **Significance inflation:** stands as, serves as, is a testament, a pivotal moment, key turning point, evolving landscape, indelible mark, deeply rooted, setting the stage for, reflects broader.
- **Superficial "-ing" tails:** …, highlighting / underscoring / emphasizing / ensuring / reflecting / symbolizing / contributing to / fostering / encompassing / enhancing. Also valuable insights, align with, resonate with.
- **Copula avoidance:** serves as, stands as, marks, functions as, represents a, boasts, features, offers a (where "is" or "has" would do).
- **Vague attribution:** Experts argue, Observers have cited, Industry reports, Some critics argue, several sources (when only one is cited).
- **Promotional (historical, 2023–2025):** boasts a, vibrant, rich, profound, showcasing, exemplifies, commitment to, nestled, in the heart of, groundbreaking, renowned, diverse array.
- **Pangram n-grams [S, vendor]:** "In today's fast-paced world" (35×), "we must delve into" (45×), "it's crucial to note that" (22×), "the ever-evolving landscape of" (18×), "navigate the tapestry of", "testament to human".

### EN: Tier 3 (weak alone; Wikipedia's "Ineffective indicators") [P]

Perfect grammar; mixed registers; "bland" or "robotic" prose; formal or academic prose; and **transition words in isolation** ("Additionally", "Consequently", "Notably"). **Do not lint these as single tokens.** Lint *density* instead (see §f).

### EN: what reads as human (Wikipedia, *Signs of human writing*) [P]

Plain copulas ("there is a", "it has a"); plain verbs ("wrote", not "authored"); definite claims and superlatives ("was the first"); real qualifiers ("very", "perhaps", "tends to"); and even wordy constructions ("in order to", "as a result of"). The skill should allow these, not "polish" them away.

---

### FR: state of the evidence

**No peer-reviewed corpus study of French LLM excess vocabulary with ratios was found.** The French lists below come from press, linguists' observations and community lists. Rank them by **how many independent sources converge**, and treat ratios as unavailable. One explanation offered for the formal register of French output is that the training corpora over-represent administrative, edited-press and academic text [S, search summary of Pangram FR].

### FR: Tier 0 (artefacts)

| Pattern | Source |
|---|---|
| « Bien sûr ! », « Évidemment ! », « Absolument ! », « Je suis là pour aider » | howmanywords.app, *ChatGPT : indices de style* (25/05/2026) [S] |
| « J'espère que cela vous aide », « N'hésitez pas à… », « Excellente question ! », « Vous avez tout à fait raison ! » | humaniseur-fr skill (samber/cc-skills) [C], mirrors Wikipedia EN Tier 0 [P] |
| « En tant que modèle de langage / qu'IA… », « selon mes dernières données » | French form of Wikipedia EN *Prompt refusals* and *Knowledge-cutoff* [P, by analogy] |
| « Selon les informations disponibles », « sur la base des données accessibles » | humaniseur-fr [C] |

### FR: Tier 1 (≥3 independent sources)

| Marker | Sources |
|---|---|
| **crucial** (« il est crucial de », « rôle crucial », « crucial pour ») | Blog du Modérateur 14/02/2025 [S]; G. Desagulier (linguist, Univ. Bordeaux Montaigne), *The Conversation* 02/06/2025 [P]; JDN (Missiaen) 25/02/2025 [S]; *Contextes Didactiques, Linguistiques et Culturels* vol. 3, 2025 (qualitative; "emploi abusif du terme « crucial »") [S]; dubasque.org 2025 [S]; humaniseur-fr [C]; maps to EN *crucial* (Kobak δ = 0.037 [P]) |
| **essentiel** / « il est essentiel de » | Desagulier [P]; Stéphane Larue column [S]; humaniseur-fr [C] |
| « **il est important de noter** » / « il est essentiel de noter que » | Blog du Modérateur [S]; JDN [S]; Wikipedia EN "it's important to note" [P]; humaniseur-fr [C] |
| « **plonger dans** » / « plongez dans les détails » / « plongeons dans » | Blog du Modérateur [S]; JDN [S]; howmanywords [S]; maps to EN *delve* (r = 28 [P]) |
| « **dans un monde qui évolue à un rythme effréné** » / « en constante évolution » / « à l'ère du numérique » / « dans notre monde de plus en plus connecté » | Blog du Modérateur [S]; howmanywords [S]; humaniseur-fr [C]; maps to Pangram "In today's fast-paced world" (35×) [S] |
| Closing formulas « **En conclusion** », « en résumé », « pour résumer », « **en somme** », « en fin de compte » | JDN [S]; howmanywords [S]; humaniseur-fr [C]; Wikipedia EN *Section summaries* [P] |
| Bulleted or numbered lists as the default answer form | Desagulier [P]; howmanywords [S]; Pangram (9×) [S] |

### FR: Tier 2 (1–2 sources, or a direct translation of an EN Tier 1/2 marker)

- « **tapisserie** (de) », « **naviguer dans** les complexités / défis / nuances », « **cadre robuste** », « **exploiter** » [howmanywords, S]. These map to EN tapestry, navigate and robust, leverage [P].
- « **comme nous l'avons vu** », « **il est crucial de comprendre** » [Blog du Modérateur, S; JDN, S].
- **Emphatic adjectives:** « important », « fascinant »; **vague quantifiers:** « de nombreux… », « généralement… »; plus « nuancé », « complexe » as words to count [Desagulier, P].
- **Connectors:** « en outre », « cependant », « donc », « dorénavant » [Blog du Modérateur via Jordan Gibbs, translated from EN, S]; « en outre », « par ailleurs », « néanmoins » [gpt-watermark-remover blog, S, a vendor selling evasion, so low trust]. These are normal French connectors. **Lint density only, never the token.**
- « **défi** », « **mettre en lumière** » [dubasque.org, S]; translations of EN challenge, highlight [P].
- « **réinventé** » (about 1,033× in Gibbs's English sample, translated), « verdoyant », « bioluminescent », « inlassablement », « entrelacer » [Blog du Modérateur, S]. These come from creative-writing prompts and are irrelevant to technical reports.
- **Hedging:** « on pourrait soutenir que », « certains experts pensent », « cela pourrait être vu comme » [howmanywords, S]. **Vague attribution:** « les experts estiment », « il est largement reconnu que » [humaniseur-fr C; Wikipedia EN *Vague attributions* P].
- **Translations of EN "significance" words.** These are by analogy, not measured: « témoigne de » (testament), « souligne » (underscore), « met en évidence / en valeur » (highlight / showcase), « favoriser » (foster), « renforcer » / « améliorer » (enhance / bolster), « jouer un rôle clé / central / crucial / essentiel / majeur » (pivotal role), « s'inscrit dans » (reflects broader), « se positionne comme / se présente comme » (serves as / stands as).

### FR: Tier 3, community list only [C] (humaniseur-fr, boileau)

significatif, substantiel, holistique, disruptif, « au cœur de », « la pierre angulaire », « un levier puissant », captivant, passionnant, révolutionnaire, transformateur, optimiser, « déverrouiller le potentiel de », « dans cette optique », « à cet égard », « il convient de souligner que »; doublets (« robuste et fiable », « riche et varié »); « L'avenir s'annonce prometteur ».

**PFE genre caveat (important).** Tunisian PFE reports *conventionally* contain « Introduction générale », « Conclusion générale et perspectives », and a short intro and conclusion per chapter. Examples are « Dans ce chapitre, nous exposons le contexte général de notre projet » (see `02-reports-informatique-ia.md` §3.1, `01-school-guides.md` body skeleton). Real human reports use these too. **Keep the structure and lint the content.** A chapter conclusion that only restates the chapter's titles is the AI pattern. One that states what was decided, with a number or a named artefact, plus what the next chapter needs from it, is the human pattern.

---

## (b) Punctuation and typography markers

| Marker | Evidence | Rule for the skill |
|---|---|---|
| **Em dash (—, U+2014)** | Wikipedia: over-used by LLMs "2022 to September 2026", usually with spaces around it, where humans use commas, parentheses or colons. The page calls it weak alone and notes that some recent models now avoid it entirely [P]. Pangram: 2 vs 17 per 10k words (10×); OpenAI models 45, Anthropic 32, Gemini 3 Pro 3 [S, vendor]. Slate: "la signature des textes créés par IA" [S]. Siècle Digital 12/05/2025 [S]. Blog du Modérateur and Presse-Citron counter that it has centuries of legitimate French use and that humans get falsely accused [S]. howmanywords: 2–4 per 500 words in ChatGPT output [S]. | Tunisian technical reports rarely use the incise dash. **Ban U+2014 in body prose.** Rewrite with a comma, parentheses, a colon or two sentences. |
| **En dash (–, U+2013)** used as a sentence dash | Siècle Digital cites ZDNet on both dashes [S] | Allow only between numbers or dates (`2023–2024`, pp. `12–18`). Flag elsewhere. |
| **Curly vs straight quotes** | Wikipedia lists curly “ ” ’ instead of straight ones as a sign *for Wikipedia*, where editors type straight quotes [P] | **Does not transfer as-is to French.** French typography requires « … » with non-breaking spaces. The sign that does transfer is **inconsistency**: a mix of “ ”, " " and « » in one document [humaniseur-fr, C]. Rule: in FR, all quotes are « » (in LaTeX via `\enquote{}` with csquotes + babel-french); in EN, all `` `` '' `` (LaTeX) or all curly quotes. Never mixed. |
| **Spacing before ; : ! ?** | French typographic norm (fine NBSP U+202F before ; ! ?, NBSP U+00A0 before :) [C, humaniseur-fr; standard French typography] | LLM output often drops these. In LaTeX, babel-french inserts them automatically, so the rule is to **not** type them manually and to remove stray ASCII spaces. |
| **Unusual Unicode in prose** | Pangram: ─ 940×, ≈ 241×, ⚠ 57×, → 48× more than human [S, vendor] | Ban `→ ≈ ≥ ≤ ⚠ ✅ ❌ ─ •` in prose. Use words or proper math mode (`$\approx$`) only inside real equations. |
| **Emoji** | Wikipedia: emoji at the start of headings or list items [P]. Pangram: ✅ 167×, 1️⃣–4️⃣ 61–129×, 🚀 26× [S] | Ban all emoji. |
| **Zero-width characters** (U+200B, U+200C, U+200D, U+FEFF) | humaniseur-fr [C] | Strip them. Keep U+00A0 and U+202F. |
| **Markdown residue** (`**bold**`, `## heading`, `---`, `[text](url)`, triple backticks) | Wikipedia *Markup* [P]. Pangram: bold 43×, headings 23× [S] | Hard failure in a LaTeX or Word deliverable. |
| **Bold inside prose** | Wikipedia "Overuse of boldface" [P]. Pangram bold 43× [S] | No `\textbf` inside running paragraphs. Bold only in headings, table headers, and the defined-term convention if the school uses one. |
| **Colon-led inline headers** ("**Performance :** le système…") | Wikipedia "inline-header vertical lists" [P]. humaniseur-fr "listes verticales à en-têtes en gras suivis de deux-points" [C] | At most one such list per chapter, and only for genuinely parallel items (requirements, tools). Elsewhere, write prose. |
| **Title Case Headings** (EN) | Wikipedia [P] | EN reports use sentence case unless the school template says otherwise. FR headings are always sentence case (only the first word capitalised). |

---

## (c) Structural markers

| Pattern | Source | Why it fails in a PFE |
|---|---|---|
| **Rule of three**: triads of adjectives or phrases | Wikipedia [P]; Pangram 4× ("methods, results and conclusions") [S] | Pads a superficial analysis "to appear more comprehensive" [P]. |
| **Negative parallelism**: "not only X but also Y", "it's not X, it's Y", "Y rather than X"; FR « non seulement… mais aussi », « il ne s'agit pas de… mais de » | Wikipedia [P] ("Y rather than X" is "particularly common in recent LLM output"); Pangram 3× [S]; humaniseur-fr [C] | Rhetorical contrast with no content. |
| **Trailing present-participle clause** (", soulignant…", ", garantissant…", ", permettant ainsi de…") | Wikipedia [P]; Reinhart et al. PNAS 2025: instruction-tuned models produce present participial clauses at **2–5× the human rate** [S] | The FR equivalent « , permettant ainsi de… » is the most common form. |
| **Nominalisation density** | Reinhart et al.: 1.5–2× the human rate [S] | « la mise en place de l'optimisation de la gestion de… ». Use verbs instead. |
| **Agentless passive under-use** | Reinhart et al.: GPT-4o at about half the human rate [S] | Counter-intuitive. Human technical prose *does* use « le modèle a été entraîné sur… ». Don't "activate" every passive. |
| **Section-ending summary sentence** ("Overall, …", « En somme, … ») | Wikipedia *Section summaries* [P] | Every paragraph ends by restating itself. |
| **Outline-like "Challenges / Future outlook" ending** ("Despite these challenges…") | Wikipedia *Outline-like conclusions* [P] | Generic perspectives. Real ones name a concrete next step and say why it wasn't done. |
| **Bullet lists where prose is expected** | Pangram 9× [S]; Desagulier [P]; howmanywords [S] | Juries read lists as a lack of argument. |
| **Uniform paragraph length (3–5 sentences) and low sentence-length variance** | howmanywords [S]; the burstiness idea in GPTZero's early method [P, GPTZero support] | |
| **Synonym cycling / elegant variation** (« l'application… la plateforme… la solution… l'outil » for one object) | Wikipedia *Lexical diversity and elegant variation* [P]. It also notes that some school systems teach repetition avoidance, so it is not proof | **Technical reports must name one thing one way.** This is also a correctness rule. |
| **Interchangeable sections / no dated, named, numbered detail** | humaniseur-fr "granularité constante, sans détail daté, nommé ou chiffré" [C]. UVT charter: evaluation should value the "démarche" [P] | The strongest *positive* lever. See §f. |
| **Hedging + false balance** (« d'une part… d'autre part », « il convient de nuancer ») | howmanywords [S]; humaniseur-fr [C] | |
| **Sycophancy / chatbot address** ("Great question", addressing "you") | Wikipedia *Communication intended for the user* [P] | |
| **Fabricated or unverifiable references** (invalid DOI/ISBN, DOI to unrelated paper, links to searches) | Wikipedia *Citations* [P]. IHEC charter warns of "références fausses, inexistantes… hallucinations" [P]. UVT §10.3 makes it sanctionable [P] | **The highest-stakes marker.** An invented reference is both an AI tell and a sanctionable integrity breach. |

---

## (d) Detector mechanics and false positives

### What the detectors are

| Tool | Mechanism (as documented) | Thresholds / limits | Source |
|---|---|---|---|
| **GPTZero** | Originally **perplexity** (how predictable the text is to a language model, estimated with a fine-tuned GPT-2; low = AI-like) plus **burstiness** (the standard deviation of per-sentence perplexity; low = AI-like). "Perplexity above 85 is more likely than not from a human source." **Since autumn 2023 it uses a deep-learning classifier and no longer uses perplexity and burstiness directly.** | none published for burstiness | GPTZero support, *How do I interpret burstiness or perplexity?* [P via search]; gptzero.me/news [S] |
| **Turnitin AI writing** | Splits the text into segments and scores each sentence 0–1 with its model. The report gives the % of *prose* sentences predicted to be AI. Scores of **1–19 % show as `*%`** (hidden as less reliable, since July 2024). Claims a **false-positive rate below 1 % for documents above 20 % AI**. 54 % of false-positive sentences sit next to real AI text. **AI paraphrasing** detection was added in July 2024 and **"AI bypasser" (humanizer) detection on 27/08/2025, English only.** | ≥ 300 words, ≤ 30,000. Language lists conflict across Turnitin pages (EN/ES/JA; one page adds AR, DE, NL, TR). **No source lists French.** | Turnitin help center [S]; Campus Technology 2023 [S]; The Journal / PlagiarismToday 2025 [S] |
| **Compilatio Magister+** | A **fine-tuned LLM** trained on more than 7,000 texts from ChatGPT, Gemini, Mistral and Claude. It cuts the document into units, scores each, highlights passages and gives a global % (separate from the similarity score; the global % is not the sum of similarity + AI + unrecognised language). The vendor names its features as sentence structure, sentence length, word choice, context, tone and predictability. Vendor claims: 94–99 % accuracy, under 1 % false positives, more than 35 languages; the "98.5 %" figure has no external audit. Compilatio itself says the score is "not proof" and that a plagiarism case cannot be based on its AI score. | no published minimum length | compilatio.net/en/ai-detector-info [P]; JDN 02/07/2025 [S]; Compilatio support (403 for me; quoted in search) [S] |
| **PlagPrevent** (Tunisian vendor; SARL registered 04/01/2024) | Vendor claims detection of ChatGPT, Gemini, Claude, DeepSeek, Copilot and Mistral, **including QuillBot-"humanized" text**. Per-segment labels: pure writing / paraphrase / uncertain / human. "99.3 %" accuracy with no method published. Semantic paraphrase and cross-language (translated plagiarism) detection, more than 100 languages including **Arabic and French**, data hosted in Tunisia. **Lists DGET (Direction Générale des Études Technologiques, i.e. the ISET network) as a partner.** Used by ENIT ("Compilatio ou PlagPrevent"), ISEFC, and *La Tunisie Médicale*. | none published | plagprevent.com [P, vendor claims]; ENIT Guide de l'élève ingénieur 2024-25 (see `01-school-guides.md`) [P]; isefc.rnu.tn/Plagiat.html [S]; La Tunisie Médicale author instructions [S]; Fakto company record [S] |

**Practical consequence.** The **cross-language module** matters for Tunisian students. Writing in Arabic or English and machine-translating to French (or the reverse) is precisely what PlagPrevent says it targets. "Humanizer" paraphrasing is what Turnitin (EN) and PlagPrevent say they target. **Laundering text is the riskiest strategy, and it is also against IHEC's charter** (paraphrasing with AI is "formellement interdit") and Paris 1's charter (assimilated to plagiarism). The only robust approach is text whose content could only come from this student's project.

### Measured reliability and false positives

- **Non-native writers.** Liang, Yuksekgonul, Mao, Wu & Zou, *GPT detectors are biased against non-native English writers* (Patterns, 2023; arXiv 2304.02819). Seven detectors flagged **61.22 %** of TOEFL essays by non-native students as AI. **97.8 %** were flagged by at least one detector, and **19.8 %** by all seven, while essays by US 8th-graders were classified near-perfectly. The cause is **low perplexity from limited vocabulary and phrasing**. Making the text lexically richer removed the bias [P via search: arXiv + Stanford HAI]. *This applies directly to Tunisian students writing in French or English as a second or third language.*
- **Weber-Wulff et al. 2023**, *Testing of detection tools for AI-generated text* (Int. J. Educ. Integrity 19:26). 14 tools (12 public plus Turnitin and PlagiarismCheck) were "neither accurate nor reliable", with a **main bias toward classifying output as human**. Obfuscation and paraphrase "significantly worsen" performance [S, abstract via search; the 80 % figure was not verified].
- **Compilatio in French.** In Thierry Brouard's (Univ. de Tours) test of more than 70 documents, fully AI texts were consistently caught and humanized ones were flagged around 50 %. Of 12 fully human French documents, two showed 1–2 % and **one (from an IAE) showed 34 % AI** [S, JDN]. A Grenoble HAL paper reports detection no better than chance for some detectors, with accuracy ranging from 76 % (Compilatio Magister+) to 33 % [S, snippet only].
- **Tunisian national charter (UVT v2, 19/12/2025):** detection tools have "un niveau de précision limité (ne dépassant pas 80%)". They must be "outils d'accompagnement et non… instruments de jugement définitif". Suspicion must open "une phase de dialogue pédagogique", and the student may show "brouillons, notes ou versions successives" [P].
- **IHEC Carthage:** uses GPTZero or Turnitin, plus "l'évaluation humaine du texte notamment par les membres du jury". In case of doubt, "pour éviter les faux positifs", the ethics committee re-examines [P].
- **Humans are poor judges too.** Wikipedia: "Humans are barely better than chance at spotting LLM text", and detection tools have "non-trivial error rates" [P].

### What legitimately reads as human (and lowers false-positive risk)

All of these are good writing first:

1. **Project-specific facts**: dataset sizes, measured latencies, error counts, version numbers, dates of sprints, names of the host company's tools and teams (with permission), parameter values, and *why* a parameter was chosen. Low-perplexity generic prose is what detectors key on [GPTZero P; Liang 2023 P]. Specifics are inherently unpredictable.
2. **First-person-plural account of decisions and failures** (« nous avons d'abord essayé X ; la latence dépassait 2 s, nous sommes passés à Y »). The UVT charter asks that the student be able to explain "les connaissances, démarches et choix" [P]. Writing them down is the same work.
3. **Sentence-length variance**: mix 6-word and 35-word sentences. Burstiness [GPTZero P]; uniformity marker [howmanywords S].
4. **Plain verbs and copulas, consistent terminology** [Wikipedia *Signs of human writing* P].
5. **Real, verified, page-level citations** [Wikipedia *Citations* P; UVT §9.4 P].
6. **Keep drafts and versions** (git history of the LaTeX source). UVT explicitly accepts these as evidence of personal work [P].

---

## (e) Policies on generative AI in reports

### Tunisia

**1. National: « Charte de bon usage de l'intelligence artificielle à l'université tunisienne »**, Université Virtuelle de Tunis. Version consolidée **v2 of 19 December 2025**; the document's last page says "Version finale – 06 janvier 2026"; the PDF is dated 2026-01-07/02-10. Built from a UVT/CIFFIP workshop with Tunisian university partners, in line with MESRS policy. **[P]** https://pedagogie.uvt.rnu.tn/documents/2026/CHARTE_BONUSAGE_IA.pdf

- **Art. 1 (transparency):** any AI use that "a contribué de manière non triviale au résultat final" must be declared, explicitly, sincerely and systematically. "Non trivial" means use that "influence de façon significative le contenu, la structure, le raisonnement, l'analyse ou la présentation… au-delà d'une simple correction orthographique ou typographique".
- **Minimum content of the declaration:** tool name(s) and, where possible, version or access mode; date(s) or period of use; the precise nature of the AI's contribution; a qualitative estimate of extent (**faible < 10 %, modéré 10–50 %, élevé > 50 %**); and an explicit attestation that the original idea, problem statement, argumentative structure, methodological choices and decisions are the person's own.
- **§1.1 placement:** for evaluated written work, a dedicated section titled **« Déclaration d'usage de l'IA »**, "placée en fin de document avant la bibliographie ou en annexe".
- Non-declaration of significant use "peut être qualifié de plagiat, falsification ou tromperie".
- **§9.2:** the student must be able to explain, without AI, "les connaissances, démarches et choix" in the work. **§10.3:** submitting AI content with false facts or **non-existent references** without verification is sanctionable. **§11.2:** never upload proprietary or confidential documents (e.g. the host company's) or personal data to public AI tools. **§11.4:** graduated sanctions. **Research (§4):** AI use in a literature review must be stated in the methodology, and every reference checked against the original.

**2. IHEC Carthage: « Charte sur l'intégrité académique et l'usage raisonné de l'IA »** (GVR-CH-01-00, version 2024-2025, created 13/03/2025). Applies to licence PFE, master PFE and mémoires, and theses. **[P]**

- Legal basis for plagiarism: **décret n° 2008-2422 du 23 juin 2008** (JORT 27/06/2008). Art. 3 explicitly covers end-of-cycle students' "rapport du stage professionnel final ou… projet de fin d'études".
- **Formally forbidden:** using AI to paraphrase or rewrite someone else's text; **generating text or a literature synthesis** ("considéré comme fraude").
- **Tolerated:** planning and organising ideas; visuals and oral-presentation help (**must name the model used**); understanding, translating or summarising to understand (with verification); searching scientific databases for references (the student verifies them); **grammar, syntax and spelling correction**; Copilot in Excel/M365 for data analysis.
- The student must check with the supervisor that AI use is allowed, and "doit mentionner l'usage des outils d'IA dans son travail et la nature de leur contribution".
- **Citation format (Harvard):** in text `(ChatGPT, 2025)`. In the bibliography: `OpenAI. (2025). ChatGPT 4.5 (version du 13 mars) [grand modèle de langage]. https://chat.openai.com/chat`.
- **Detection:** GPTZero or Turnitin plus jury reading; ethics-committee review in doubtful cases. Plagiarism sanctions range from a rewrite to postponement of the defence (with any mention removed) to cancellation and a later session.

**3. Other Tunisian schools found**

- **ENIT:** all reports (PFA, PFE, stage) are analysed with Compilatio or PlagPrevent [P, guide 2024-25; see 01]. A separate "Procédure Anti Plagiat" PDF reportedly sets **≤ 10 % similarity**, with a favourable report from either tool required [S, search snippet; the site blocked my download with a WAF 420].
- **SUP'COM:** anti-plagiarism charter (June 2023), signed by students, based on décret 2008-2422. It does **not mention AI** [P].
- **ISEFC:** similarity report produced on PlagPrevent for theses, mémoires and stage reports [S].
- **DGET / ISET:** PlagPrevent lists DGET as a partner [P, vendor page]. **No DGET circular on AI was found.**
- **ESPRIT, INSAT, ENSI, ministry circular specific to PFE AI disclosure: not found online.** Default to the UVT national charter plus the school's own instructions, and tell the student to ask the supervisor (all charters require this).

### Reference policies often copied

- **Sciences Po (27/01/2023):** use of ChatGPT or any AI tool "sans mention explicite" is "pour le moment strictement interdit" for written and oral work outside supervised teaching use. Sanctions can reach exclusion from the institution or from French higher education [S; Euronews, Siècle Digital, Reuters].
- **Université Paris 1 Panthéon-Sorbonne, Charte IAg** (2026) [P]: AI-generated content "est assimilable au travail d'un tiers". Presenting it as personal is "déloyauté intellectuelle". **AI paraphrasing to evade plagiarism detection is "assimilée à du plagiat"**. Students must "Déclarer l'usage de l'IAg… selon les modalités précisées par l'enseignant (par exemple, note de bas de page, annexe, encadré de méthodologie)". The charter uses an "AI-assisted" level: "mention et justification du rôle joué par l'IA". Substantial use in research (text, code, figures, summaries) is stated in the methodology or a dedicated note.
- **Université Laval (Québec), from winter 2026** [P]: a mandatory AI declaration in the **avant-propos** of every mémoire or thesis, *including when no tool was used*. A missing declaration delays deposit. Model: « Avec l'accord de [ma directrice/mon directeur de recherche], des outils d'intelligence artificielle générative ont été utilisés [spécifiez] … et les contenus qu'ils ont générés ont été systématiquement contre-vérifiés. Ils ont servi à […]. Les contributions générées par l'IA sont explicitement mentionnées dans [la section Méthodologie / les notes / une annexe / la bibliographie]. » It also asks for declaration of AI features built into Word, Excel or Canva, and recommends keeping a usage log (journal de bord).
- **Université d'Angers (Polytech) charter:** omitting the mention can lead to the report or mémoire being refused [S]. **INRS** publishes a declaration form (FR/EN .docx) [S].

### Recommended model: « Déclaration d'utilisation de l'IA générative »

Built to satisfy **UVT Art. 1** (all minimum fields), **IHEC** (nature of contribution plus Harvard citation), and **Laval / Paris 1** (attestation, verification, location of the detailed mentions). Place it **as its own section before the bibliography** (UVT §1.1), or in the avant-propos if the school prefers. The skill must fill in the bracketed fields from what the student *actually* did, never from defaults. If no AI was used, keep the section and say so (Laval practice).

> **Déclaration d'utilisation de l'intelligence artificielle générative**
>
> Conformément à la Charte de bon usage de l'intelligence artificielle à l'université tunisienne (UVT, version 2, décembre 2025) et aux consignes de [établissement], je déclare ce qui suit.
>
> **Outils utilisés.** [Nom de l'outil, éditeur, version ou mode d'accès, p. ex. Claude (Anthropic), interface web, modèle Opus] ; période d'utilisation : [mois/année – mois/année].
>
> **Nature de l'apport.** Ces outils ont servi à : [p. ex. reformuler et corriger la langue de passages que j'avais rédigés ; proposer une structure de chapitre que j'ai ensuite modifiée ; mettre en forme le document LaTeX ; expliquer des messages d'erreur lors du développement]. Ils n'ont pas servi à : [produire les résultats expérimentaux, les mesures, les choix de conception, la revue de littérature, les références bibliographiques].
>
> **Ampleur estimée de l'apport.** [faible (< 10 %) / modéré (10–50 %) / élevé (> 50 %)], principalement sur [la rédaction / la mise en forme / …].
>
> **Vérification.** Tout contenu issu de ces outils a été relu, corrigé et vérifié par moi-même ; chaque référence citée a été consultée dans sa source originale. Aucun document confidentiel de [organisme d'accueil] ni aucune donnée personnelle n'a été soumis à un outil d'IA public.
>
> **Attestation.** L'idée du projet, la problématique, la démarche méthodologique, les choix techniques, le travail réalisé et les résultats présentés dans ce rapport sont les miens [et ceux de mon binôme]. Je suis en mesure d'expliquer chacun d'eux sans recourir à l'IA. L'usage décrit ci-dessus a été [autorisé / discuté] avec mon encadrant(e) académique, [Nom].
>
> [Lieu], le [date]. [Prénom NOM], signature

English variant: the same five headings (*Tools used / Nature of the contribution / Estimated extent / Verification / Attestation*). Use it when the report is in English, and cite the same charter.

**Bibliography entry when an AI output is quoted** (IHEC Harvard format [P]): `Anthropic. (2026). Claude (version du JJ mois) [grand modèle de langage]. https://claude.ai`.

---

## (f) Lint rules (regex) and rewriting guidance

Conventions: **Python `re` syntax**, run with `re.IGNORECASE | re.UNICODE | re.MULTILINE` unless noted. Run on the **plain text extracted from the LaTeX body** (strip commands, but keep `\textbf{…}` markers for R-T4). Exclude verbatim, code listings, bibliography, quotations inside `\enquote{}`/« » longer than 10 words (cited text), and the declaration section itself.

Severity: **E** = error (must fix), **W** = warning (fix unless justified), **D** = density rule (counts per 1,000 words).

### Tier 0: artefacts (E)

```text
R-A1  (?:as an ai(?: language)? model|as a large language model|en tant qu(?:e|')\s*(?:mod[eè]le de langage|intelligence artificielle|ia)\b)
R-A2  (?:as of my (?:last|latest) (?:knowledge|training) (?:update|cut-?off)|selon mes derni[eè]res (?:donn[ée]es|informations)|[àa] la date de ma derni[eè]re mise [àa] jour)
R-A3  (?:^|[.!?]\s+)(?:certainly|of course|absolutely|sure|great question|bien s[uû]r|[ée]videmment|absolument|excellente question)\s*!
R-A4  (?:i hope this helps|let me know if|feel free to|would you like me to|j'esp[eè]re que cela (?:vous )?aide|n'h[ée]sitez pas [àa]|je suis l[àa] pour (?:vous )?aider|voulez-vous que je)
R-A5  (?::?contentReference\[|oaicite|utm_source=(?:chatgpt|openai|claude|perplexity))
R-A6  \[(?:ins[ée]rer|insert|nom de|name of|date|url|placeholder|à compléter|TODO)[^\]]*\]
R-A7  (?:here(?:'|’)s (?:a|an|the|what)|voici (?:un|une|le|la|les) (?:aper[çc]u|r[ée]sum[ée]|version|proposition))\b
```

### Typography (E unless noted)

```text
R-P1  —                                   # U+2014 em dash: forbidden in body prose
R-P2  (?<!\d)\s?–\s?(?!\d)                # U+2013 en dash not between digits
R-P3  [\u2192\u2190\u21D2\u2248\u2265\u2264\u26A0\u2705\u274C\u2500\u2022\u2713\u2714]   # → ← ⇒ ≈ ≥ ≤ ⚠ ✅ ❌ ─ • ✓ ✔ in prose (allow in math mode)
R-P4  [\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F\u20E3]                                  # emoji / keycaps
R-P5  [\u200B\u200C\u200D\uFEFF]          # zero-width chars: strip silently
R-P6  (?:\*\*[^*\n]+\*\*|^#{1,6}\s|^-{3,}\s*$|\[[^\]]+\]\(https?://|```)                # Markdown residue
R-P7  (FR docs) ["“”](?=[^"“”\n]{1,200}["“”])                                           # English quotes in French text → use « »
R-P8  (FR docs) [ \t](?=[;:!?»])|(?<=«)[ \t]                                            # typed ASCII space before ; : ! ? » (let babel-french handle it); W
R-P9  (mixed quotes) document contains ≥1 of [“”] AND ≥1 of ["] in prose → W (inconsistent)
```

### Headings (W)

```text
R-H1  (EN) ^\\(?:chapter|section|subsection)\*?\{(?:[A-Z][a-z]+\s+){2,}[A-Z][a-z]+\}     # Title Case Heading (3+ capitalised words); whitelist proper nouns
R-H2  (FR) ^\\(?:chapter|section|subsection)\*?\{[^}]*\b(?:[A-ZÉÈ][a-zéèêàç]+\s){2,}      # capitalised words mid-heading
R-H3  ^\\(?:section|subsection)\*?\{\s*[\U0001F300-\U0001FAFF\u2600-\u27BF]               # emoji in heading (E)
R-H4  \\(?:section|subsection)\*?\{(?:d[ée]fis et perspectives|challenges and (?:legacy|future)|future (?:outlook|prospects)|points cl[ée]s [àa] retenir|key takeaways)\}
```

### Lexical (W per hit, plus D thresholds)

```text
# EN, Tier 1 (W on every hit)
R-L1  \b(?:delv(?:e|es|ed|ing)|underscor(?:e|es|ed|ing)|showcas(?:e|es|ed|ing)|meticulous(?:ly)?|intricat(?:e|ely|acies)|commendable|tapestry|camaraderie)\b
# EN, Tier 2 (D: > 3 distinct hits / 1000 words → W)
R-L2  \b(?:pivotal|testament|crucial|vibrant|landscape|realm|leverag(?:e|es|ed|ing)|foster(?:s|ed|ing)?|bolster(?:s|ed|ing)?|garner(?:s|ed)?|enhanc(?:e|es|ed|ing)|interplay|multifaceted|robust|seamless(?:ly)?|holistic|nuanced|groundbreaking|renowned|boasts?|align(?:s|ed)? with|resonat(?:e|es)|valuable insights?|deep dive|ever-evolving|fast-paced)\b
R-L3  \b(?:serves as|stands as|functions as|is a testament to|plays? a (?:pivotal|crucial|key|vital) role|setting the stage|indelible mark|evolving landscape|in today'?s (?:fast-paced|digital|rapidly)|it(?:'|’)s (?:important|crucial|worth) (?:to note|noting))\b

# FR, Tier 1 (W on every hit)
R-L4  \bil (?:est|demeure|reste) (?:crucial|essentiel|primordial|important|fondamental|indispensable) de (?:noter|souligner|comprendre|rappeler|garder [àa] l'esprit)\b
R-L5  \b(?:plong(?:er|eons|ez|e) (?:dans|au c[œoe]ur)|dans un monde (?:en (?:constante|perp[ée]tuelle) [ée]volution|qui [ée]volue|o[uù])|[àa] l'[èe]re (?:du num[ée]rique|de l'ia|de la transformation)|en constante [ée]volution|monde de plus en plus (?:connect[ée]|num[ée]rique)|tapisserie|naviguer (?:dans|[àa] travers) (?:les|la|le)|comme nous l'avons vu)\b
# FR, Tier 2 (D: > 3 distinct hits / 1000 words → W; "crucial"/"essentiel" alone: > 2 / 1000 → W)
R-L6  \b(?:crucia(?:l|le|ux|les)|essentiel(?:le|s|les)?|primordia(?:l|le|ux)|incontournables?|pierre angulaire|levier (?:puissant|essentiel|majeur)|au c[œoe]ur (?:de|du|des)|cadre robuste|robustes?|holistique|disruptif|transformateur|r[ée]volutionnaire|fascinant|captivant|d[ée]verrouiller|t[ée]moign(?:e|ent|er) de|mettre en lumi[èe]re|met(?:tent)? en lumi[èe]re|souligne(?:nt)? (?:l'importance|le r[ôo]le)|s'inscri(?:t|vent) dans (?:une|la) (?:dynamique|d[ée]marche|logique)|jou(?:e|ent|er) un r[ôo]le (?:cl[ée]|crucial|essentiel|central|majeur|d[ée]terminant|pr[ée]pond[ée]rant))\b
R-L7  \b(?:les experts (?:estiment|s'accordent)|il est (?:largement|commun[ée]ment) (?:reconnu|admis)|certains (?:experts|observateurs|critiques) (?:pensent|estiment|soulignent)|on pourrait (?:soutenir|dire|arguer) que|selon (?:de nombreuses|plusieurs) sources)\b   # vague attribution; W unless followed by a \cite within 1 sentence
R-L8  \b(?:en somme|en fin de compte|au final|pour r[ée]sumer|en r[ée]sum[ée]|l'avenir s'annonce prometteur|in summary|overall,|in conclusion|to sum up)\b   # paragraph-final summary; W when in the last sentence of a paragraph that is NOT \chapter*{Conclusion…}
```

### Structural (D / W)

```text
R-S1  not only\b[^.]{0,80}\bbut (?:also)?|\bnon seulement\b[^.]{0,80}\bmais (?:aussi|[ée]galement|encore)|\bil ne s'agit pas (?:seulement |uniquement )?de\b[^.]{0,80}\bmais (?:de|bien)|\bit(?:'|’)s not\b[^.]{0,40}\bit(?:'|’)s\b      # negative parallelism; D: > 1 / 1000 words → W
R-S2  ,\s+(?:soulignant|mettant en (?:lumi[èe]re|[ée]vidence|valeur)|garantissant|assurant|permettant ainsi|renfor[çc]ant|favorisant|t[ée]moignant|refl[ée]tant|highlighting|underscoring|emphasizing|ensuring|reflecting|fostering|showcasing|contributing to)\b[^.]*\.     # trailing participle tail; D: > 2 / 1000 → W
R-S3  \b(\w+), (\w+),? (?:et|and) (\w+)\b      # triad (adjectives/nouns); count per paragraph; ≥ 2 triads in one paragraph → W; > 4 / 1000 words → W
R-S4  \b(?:d'une part)\b[^.]*\.\s*[^.]*\b(?:d'autre part)\b   # false balance; info only
R-S5  (paragraph metrics) per section: stdev(sentence length in words) < 5 OR > 70 % of paragraphs with 3–5 sentences → W "uniform rhythm"
R-S6  (list ratio) lines in itemize/enumerate ÷ total body lines > 0.25 in any chapter except "Analyse des besoins"/"Spécification" → W
R-S7  (bold in prose) \\textbf\{[^}]{1,60}\}\s*:? inside a paragraph (not heading / table / first cell) → W; > 3 per page → E
R-S8  (inline-header list) \\item\s*\\textbf\{[^}]+\}\s*:   ; > 1 such list per chapter → W
R-S9  (specificity) per paragraph of ≥ 60 words: zero matches of  \d|\\cite|\\ref|[A-Z][A-Za-z0-9]+(?:[-_.][A-Za-z0-9]+)+|\b(?:nous avons|we (?:chose|measured|used|tried))\b  → W "generic paragraph: add a number, a named artefact, a reference, or the decision taken"
R-S10 (term consistency) the same \ref'd object referred to by ≥ 3 different nouns from {application, plateforme, solution, outil, système, logiciel} within one section → W "elegant variation"
R-S11 (chapter conclusion echo) Jaccard(word set of chapter conclusion, word set of that chapter's \section titles) > 0.6 AND no digit in conclusion → W "conclusion only restates the plan"
```

### Citations (E)

```text
R-C1  every \cite key must exist in the .bib; every .bib entry with doi= must match ^10\.\d{4,9}/\S+$
R-C2  url= containing (?:google\.[a-z.]+/search|bing\.com/search|chatgpt\.com|chat\.openai\.com/share)  → E (link to a search / a chat)
R-C3  @book without pages= or url= → W (Wikipedia: "book citations without page numbers")
R-C4  The skill must never invent a reference: every reference originates from the student-supplied .bib or a fetched, verified source (UVT §10.3).
```

### Rewriting guidance (what the generator does, not just what the linter forbids)

1. **Start from the student's facts, not from a topic.** Before drafting a section, the skill asks for or reads the concrete inputs: numbers, dates, tool versions, what failed, what the supervisor asked for, screenshots. If a paragraph has none, the skill asks the student rather than padding (R-S9). *This one rule removes most markers at once.*
2. **Name, don't qualify.** Replace « joue un rôle crucial dans la performance » with « réduit le temps de réponse de 1,8 s à 0,4 s (tableau 4.2) ». Replace "a robust framework" with the framework's name and the property that was tested.
3. **Use « est / a / permet » freely.** Plain copulas and verbs read as human [Wikipedia P]. Drop « se positionne comme », « s'impose comme », « constitue un véritable ».
4. **One object, one name.** Define « la plateforme *X* » once and keep it. Repetition is correct in technical French.
5. **Cut the last sentence of a paragraph if it only restates the paragraph.** Keep chapter conclusions (genre), but make them carry a result and a hand-off: « Le modèle retenu (XGBoost, F1 = 0,87) sert d'entrée au chapitre 4, où il est intégré à l'API. »
6. **Break triads.** Keep two items if two are true, or four if four are true. Don't round to three.
7. **Prose over bullets** except for requirement lists, tool inventories and test-case tables, which are genuinely tabular.
8. **Vary rhythm deliberately.** Follow a long explanatory sentence with a short one that states the outcome. Don't impose a fixed 3–5-sentence paragraph.
9. **Allow the student's voice**: « nous » (the Tunisian PFE norm), an honest limitation (« faute d'accès aux données de production, les tests ont porté sur un jeu synthétique de 5 000 lignes »), and real hedges where they are warranted (« semble », « dans nos tests »).
10. **Punctuation**: commas, parentheses and colons instead of dashes; « » in French; no bold in sentences; no emoji or arrows.
11. **Don't over-correct.** Wikipedia warns that perfect grammar, formal register and isolated connectors are *not* AI signs [P]. Don't randomise errors or inject typos. That is the "humanizer" behaviour detectors now target [Turnitin bypasser S; PlagPrevent P], and it degrades the report.
12. **Never launder.** No AI paraphrasing of others' text (IHEC "formellement interdit"; Paris 1 "assimilée à du plagiat" [P]), and no translate-then-paraphrase (PlagPrevent cross-language [P]). Quote and cite instead.
13. **Always emit the declaration** (§e model), filled with what really happened. The national charter treats non-declaration of significant use as a possible "plagiat, falsification ou tromperie" [P]. The declaration is the protection, not a risk.
14. **Re-check list freshness every 6 months.** Wikipedia's era lists show the vocabulary drifting by model generation (2026 models favour "foster, leverage, multifaceted, quietly, steady") [P].

---

## Sources

### Research papers
- Kobak, González-Márquez, Horvát, Lause. *Delving into LLM-assisted writing in biomedical publications through excess vocabulary* (arXiv 2406.07016 v5; first title "…ChatGPT usage in academic writing…") [P]: https://arxiv.org/html/2406.07016v5
- Liang et al. 2024, *Monitoring AI-Modified Content at Scale: A Case Study on the Impact of ChatGPT on AI Conference Peer Reviews* [P]: https://arxiv.org/abs/2403.07183 · https://arxiv.org/html/2403.07183; The Register write-up [S]: https://www.theregister.com/2024/03/19/ai_researchers_reviewing_peers/
- Liang, Yuksekgonul, Mao, Wu, Zou 2023, *GPT detectors are biased against non-native English writers* (Patterns) [P/S]: https://arxiv.org/html/2304.02819v3 · https://hai.stanford.edu/news/ai-detectors-biased-against-non-native-english-writers
- Reinhart, Markey, Laudenbach, Brown, *Do LLMs write like humans? Variation in grammatical and rhetorical styles* (PNAS 2025) [S]: https://arxiv.org/html/2410.16107v2 · https://www.cmu.edu/news/stories/archives/2025/february/is-it-human-or-is-it-ai
- Weber-Wulff et al. 2023, *Testing of detection tools for AI-generated text* (IJEI 19:26) [S]: https://arxiv.org/abs/2306.15666v2
- Juzek & Ward, *Why Does ChatGPT "Delve" So Much?* (on the causes of lexical over-representation) [S]: https://arxiv.org/html/2412.11385v1

### Guides and analyses
- Wikipedia: *Signs of AI writing* (read in full, 3 passes) [P]: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing. French Wikipedia bans AI-drafted articles (poll closed 14 Sept, 104/113) [S]: https://korben.info/wikipedia-en-francais-interdit-la-redaction-par-ia.html. **No French equivalent of the "Signs" page could be confirmed.**
- Pangram, *9 signes révélateurs d'un texte rédigé par une IA* [S, vendor]: https://www.pangram.com/fr/signs-of-ai-writing
- G. Desagulier, *Vocabulaire et diversité linguistique : comment l'IA appauvrit le langage*, The Conversation, 02/06/2025 [P]: https://theconversation.com/vocabulaire-et-diversite-linguistique-comment-lia-appauvrit-le-langage-252944
- Blog du Modérateur, *ChatGPT : quels sont les mots les plus utilisés* (14/02/2025) [S]: https://www.blogdumoderateur.com/chatgpt-mots-utilises-chatbot/ · *Le tiret cadratin est mort — vive le tiret cadratin* [S]: https://www.blogdumoderateur.com/tiret-cadratin-mort-vive-tiret-cadratin/
- Journal du Net (I. Missiaen, 25/02/2025) [S]: https://www.journaldunet.com/management/emploi-cadres/1539365-im1-collegue-utilise-chatgpt/
- Siècle Digital (12/05/2025), on the em dash [S]: https://siecledigital.fr/2025/05/12/ce-detail-typique-de-chatgpt-permet-de-savoir-si-vous-avez-utilise-chatgpt-et-voici-comment-leviter/
- Slate.fr [S]: https://www.slate.fr/tech-internet/intelligence-artificielle-ia-chatbot-chatgpt-texte-litterature-internet-ecriture · Presse-Citron [S]: https://www.presse-citron.net/il-y-a-un-signe-evident-qui-trahirait-les-utilisateurs-de-chatgpt-que-vous-devez-absolument-connaitre/ · S. Larue [S]: https://stephanelarue.com/tiret-cadratin-ce-signe-de-ponctuation-accuse-de-trahir-chatgpt/
- howmanywords.app (25/05/2026) [S]: https://howmanywords.app/fr/blog/chatgpt-style-ecriture-indices
- *Contextes Didactiques, Linguistiques et Culturels* vol. 3 (2025) [S]: https://asjp.cerist.dz/en/downArticle/928/3/1/272707 · dubasque.org [S]: https://dubasque.org/les-mots-qui-trahissent-lintelligence-artificielle-ia-generative-plaidoyer-pour-une-vigilance-lexicale/
- Community skills [C]: https://github.com/samber/cc-skills/blob/main/skills/humaniseur-fr/SKILL.md · https://github.com/alxbd/boileau/blob/main/SKILL.md

### Detectors
- GPTZero, perplexity and burstiness support article [P via search]: https://support.gptzero.me/hc/en-us/articles/15130070230551-How-do-I-interpret-burstiness-or-perplexity
- Turnitin [S]: https://help.turnitin.com/ai-writing-detection.htm · https://helpcenter.turnitin.com/hc/en-us/articles/46245332050317 · https://guides.turnitin.com/hc/en-us/articles/28477544839821 (403 for me) · https://campustechnology.com/articles/2023/05/turnitin-says-its-ai-detector-analyzed-38m-submissions-in-six-weeks.aspx · https://www.plagiarismtoday.com/2025/08/27/turnitin-launches-anti-ai-humanizer-feature/
- Compilatio [P]: https://www.compilatio.net/en/ai-detector-info · JDN test 02/07/2025 [S]: https://www.journaldunet.com/intelligence-artificielle/1542833-98-5-de-precision-cette-solution-francaise-peut-elle-vraiment-identifier-les-textes-generes-par-ia/ · Grenoble HAL [S]: https://hal.univ-grenoble-alpes.fr/hal-04578682/document
- PlagPrevent [P, vendor]: https://plagprevent.com/?lang=en · https://isefc.rnu.tn/Plagiat.html [S] · https://fakto.ch/company/1849387F [S] · https://archives.latunisiemedicale.com/authors%20instruction%20tunis%20med%20Jan%202026.pdf [S]

### Policies
- UVT / MESRS national charter v2 (19/12/2025) [P]: https://pedagogie.uvt.rnu.tn/documents/2026/CHARTE_BONUSAGE_IA.pdf
- IHEC Carthage charter (13/03/2025) [P]: https://ihec.rnu.tn/userfiles/files/Charte%20sur%20l%E2%80%99inte%CC%81grite%CC%81%20acade%CC%81mique%20et%20l%E2%80%99usage%20raisonne%CC%81%20de%20l%E2%80%99Intelligence%20Artificielle%20de%20l%E2%80%99%20IHEC%20CARTHAGE%20(1)%20(2).pdf
- SUP'COM anti-plagiarism charter (2023) [P]: https://www.supcom.tn/storage/app/public/pages/June2023/CHARTE%20ANTI%20PLAGIAT%20SUPCOM.pdf
- ENIT anti-plagiarism procedure [S, blocked]: https://enit.rnu.tn/pdf/Qualite/Proc%C3%A9dure%20Anti%20Plagiat.pdf
- Paris 1 Panthéon-Sorbonne Charte IAg [P]: https://www.pantheonsorbonne.fr/sites/default/files/inline-files/Charte-IAg_0.pdf
- Sciences Po 2023 [S]: https://www.euronews.com/2023/01/28/france-chatgpt-university · https://siecledigital.fr/2023/01/27/interdiction-chatgpt-sciences-po/
- Université Laval mandatory declaration (07/01/2026) [P]: https://www.fesp.ulaval.ca/system/files/public/memoires-theses/declaration_obligatoire_IA_generative.pdf
- Angers Polytech [S]: https://bienvenue.univ-angers.fr/wp-content/uploads/sites/30/2026/06/POLYTECH-Charte-IA.pdf · INRS form [S]: https://inrs.ca/wp-content/uploads/INRS-Fiche-declaration-utilisation-IAG-etudes-2025-v202509.docx

### Not found / open
- ESPRIT, INSAT, ENSI or DGET texts on generative AI in PFE reports; a MESRS circular specific to PFE AI disclosure.
- A quantitative French-language excess-vocabulary study (ratios) comparable to Kobak or Liang.
- A French "Signes d'écriture par IA" Wikipedia page (reported by a blog, not confirmed).
- Turnitin AI detection for **French**: no source lists it. Compilatio and PlagPrevent are the detectors that matter for French PFE reports.
