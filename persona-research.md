# Persona Design — Best Practices, Frameworks & Human-Facing Tools

_Compiled research brief. All URLs are canonical references; spot-check before publication._

---

## 1. Core Principles of Persona Design

### 1.1 UX Research Personas

**Alan Cooper's Goal-Directed Personas** (origin: *The Inmates Are Running the Asylum*, 1999; formalized in *About Face*, 4e, 2014)
- Personas are **archetypes, not stereotypes** — composites derived from qualitative field research, not demographic fabrication.
- Three goal levels: **Life goals** (long-term aspirations), **End goals** (what to accomplish), **Experience goals** (how to feel).
- Designate one **primary persona**; satisfying them should not leave secondaries unhappy.
- Persona types: primary, secondary, supplemental, customer, served, negative ("anti-persona").
- Source: Cooper, Reimann, Cronin, Noessel, *About Face* 4e, Wiley 2014 — https://www.wiley.com/en-us/About+Face%3A+The+Essentials+of+Interaction+Design%2C+4th+Edition-p-9781118766576

**Nielsen Norman Group guidance** — personas are communication artifacts grounded in research, not creative writing.
- 3 persona types (Kate Kaplan): lightweight/proto, qualitative (5–30 interviews), statistical (survey-validated).
- Keep to 3–5 personas; update as research evolves; behaviors + goals over demographics; actively used in decisions.
- https://www.nngroup.com/articles/persona/
- https://www.nngroup.com/articles/persona-vs-archetype/
- https://www.nngroup.com/articles/persona-types/
- https://www.nngroup.com/articles/personas-study-guide/

**Proto-personas vs research-based** (Jeff Gothelf, *Lean UX* 3e)
- Proto-personas = hypothesis personas drafted pre-research; must be explicitly labeled assumptions to be tested and replaced.
- https://www.oreilly.com/library/view/lean-ux-3rd/9781098116293/

### 1.2 Conversational AI Personas

- **Voice** = stable product personality. **Tone** = situational modulation. Consistency is the single strongest persona signal.
- Foundational texts:
  - Cathy Pearl, *Designing Voice User Interfaces* (O'Reilly 2016) — persona emerges whether designed or not. https://www.oreilly.com/library/view/designing-voice-user/9781491955406/
  - Erika Hall, *Conversational Design* (A Book Apart 2018) — apply Grice's cooperative maxims. https://abookapart.com/products/conversational-design
- Industry canonical guides:
  - Google Conversation Design — "Create a persona" + sample-dialogs-before-flows methodology. https://developers.google.com/assistant/conversation-design/create-a-persona
  - Amazon Alexa Design Guide. https://developer.amazon.com/en-US/docs/alexa/alexa-design/design.html
  - Microsoft Bot Framework — principles of bot design. https://learn.microsoft.com/en-us/azure/bot-service/bot-service-design-principles
- **Persona Bible**: backstory, values, speech patterns, tone matrix across contexts, do/don't word lists, sample dialogs, embodiment rules (does it claim to be human?).
- **LLM system-prompt patterns**:
  - Anthropic, "Claude's Character" — specify stable traits, not rule lists. https://www.anthropic.com/research/claude-character
  - OpenAI Model Spec — defines assistant persona, chain of command, safety/helpfulness trade-offs. https://model-spec.openai.com/
  - Common scaffold: Identity → Traits → Style rules → Boundaries → Few-shot exemplars → Meta-rules.
- **Character.AI pattern**: short public Description + long private Definition; greetings anchor the voice; example dialogs outweigh adjective lists (few-shot > tell).
- **Replika pattern**: onboarding as character-creation ritual (IKEA effect); memory surfacing as continuity cue; affective mirroring (with sycophancy risk).

### 1.3 Brand Personas

- **Jennifer Aaker's 5 Brand Personality Dimensions** (JMR 1997): Sincerity, Excitement, Competence, Sophistication, Ruggedness. https://doi.org/10.1177/002224379703400304
- **Pearson & Mark — 12 Archetypes** (*The Hero and the Outlaw*, 2001). Grouped by motivation:
  - Provide Structure: Ruler, Creator, Caregiver
  - Leave a Mark: Hero, Outlaw, Magician
  - Connect/Belong: Lover, Jester, Everyman
  - Pursue/Learn: Innocent, Sage, Explorer
  - Each archetype ships with: core desire, goal, fear, strategy, trap, gift.
- **NN/g 4 Tone-of-Voice Dimensions** (Kate Moran): Funny↔Serious, Formal↔Casual, Respectful↔Irreverent, Enthusiastic↔Matter-of-fact. https://www.nngroup.com/articles/tone-of-voice-dimensions/
- Additional frameworks: Kapferer's Brand Identity Prism; Keller's CBBE Brand Resonance Pyramid.

---

## 2. Common Frameworks & Templates

| Framework | Origin | Core Idea | Best Use |
|---|---|---|---|
| Cooper Persona Template | *About Face* 4e | Name, goals (life/end/experience), behaviors, frustrations, narrative vignette | Rigorous UX personas |
| Lean Persona Canvas | Gothelf, *Lean UX* | 4-quadrant whiteboard proto-persona | Early-stage alignment |
| Empathy Map | Dave Gray / XPLANE | Says, Thinks, Does, Feels (+Pains, Gains) | Surface emotional/cognitive state |
| Jobs-To-Be-Done | Christensen, Ulwick | "When [situation], I want to [motivation], so I can [outcome]" | Behavior over identity |
| 5E Framework | Buchanan; popularized by Indi Young | Entice → Enter → Engage → Exit → Extend | Pair persona with longitudinal journey |
| Persona Spectrum | Microsoft Inclusive Design (Kat Holmes) | Permanent / Temporary / Situational ability mismatch | Inclusive design |
| Aaker Brand Dimensions | Aaker 1997 | 5 personality axes | Brand voice calibration |
| Pearson/Mark 12 Archetypes | Pearson & Mark 2001 | Mythic archetype selection | Brand persona North Star |
| NN/g 4 Tone Dimensions | Kate Moran, NN/g | 4 spectrums of tone | Operational tone matrix |

Key references:
- Empathy map: https://www.nngroup.com/articles/empathy-mapping/ ; https://gamestorming.com/empathy-map/
- JTBD: https://hbr.org/2016/09/know-your-customers-jobs-to-be-done ; https://www.whencoffeeandkalecompete.com/
- Microsoft Inclusive Design: https://inclusive.microsoft.design/ ; Holmes, *Mismatch* (MIT Press 2018) — https://mitpress.mit.edu/9780262539487/mismatch/

---

## 3. Human-Facing Tools & Platforms

### 3.1 Tool-by-tool

| # | Tool | Category | AI vs Manual | Free tier | Entry paid | Best for | URL |
|---|---|---|---|---|---|---|---|
| 1 | **Xtensio** | Template/doc editor | Manual + AI assist | Yes | ~$15/mo | Polished presentable personas | https://xtensio.com/user-persona-template/ |
| 2 | **UXPressia** | Persona + journey suite | Hybrid | Yes | ~$16/mo | Personas tied to journey maps | https://uxpressia.com/ |
| 3 | **HubSpot Make My Persona** | Free guided wizard | Manual | Free only | — | Quick first buyer persona | https://www.hubspot.com/make-my-persona |
| 4 | **Character.ai** | Conversational AI characters | AI (LLM) | Yes | ~$9.99/mo c.ai+ | Roleplay / chat characters | https://character.ai/ |
| 5 | **Persona by Typeform** | Form-based persona quizzes | Manual logic | Yes | ~$25/mo | Audience-sorting quizzes | https://www.typeform.com/templates/c/quizzes/persona-quiz/ |
| 6 | **Miro** | Whiteboard templates | Manual (+AI add-on) | Yes | ~$8/user/mo | Remote persona workshops | https://miro.com/templates/personas/ |
| 7 | **Mural** | Whiteboard templates | Manual (+AI) | Yes | ~$9.99/user/mo | Enterprise design thinking | https://www.mural.co/templates/persona |
| 8 | **Figma / FigJam** | Design + whiteboard | Manual | Yes | ~$5–15/editor/mo | Personas beside UI designs | https://www.figma.com/community/tag/persona |
| 9 | **Userforge** | Dedicated persona tool | Manual | Trial | ~$9–29/user/mo | Small UX teams | https://userforge.com/ |
| 10 | **Personapp.io** | Minimal one-card sketch | Manual | Free only | — | Lean proto-personas | http://personapp.io/ |
| 11 | **Smaply** | Journey + persona suite | Manual (+AI) | Yes | ~$25/mo | Service designers / CX | https://www.smaply.com/ |
| 12 | **Delve.ai** | Analytics-driven persona AI | AI (data) | Yes | ~$71/mo | Data-backed marketing personas | https://www.delve.ai/ |
| 13 | **Userpersona.dev** | AI persona generator | AI (LLM) | Free | — | Founders needing instant persona | https://userpersona.dev/ |
| 14 | **Persona.ai** (name collision) | AI voice agents — NOT UX | AI | — | Enterprise | Voice-agent builders | https://www.persona.ai/ |

### 3.2 AI vs Manual Split

- **Primarily AI-generated**: Delve.ai (analytics→persona), Userpersona.dev (prompt→persona), Character.ai (conversational), Persona.ai (voice agents, off-topic).
- **Hybrid (AI on top of templates)**: UXPressia, Smaply, Xtensio, Miro, Mural, Figma (plugins).
- **Primarily manual**: HubSpot Make My Persona, Typeform quizzes, Userforge, Personapp.io, FigJam templates.

### 3.3 Name-collision warning
"Persona" is overloaded. `withpersona.com` = identity/KYC verification (unrelated). `persona.ai` currently = AI voice-agent company. Neither is a UX persona builder.

---

## 4. Pitfalls to Avoid

### 4.1 UX Persona Pitfalls
- **Stereotyping** — demographic shorthand ("Soccer Mom Sarah, 38, yoga") smuggling cultural bias. Require every attribute to trace to an observation.
- **Demographic-heavy, behavior-light** — beautiful posters, no goals. Cooper: demographics only if they drive behavior. https://www.nngroup.com/articles/why-personas-fail/
- **Too many personas** — 8–12 dilute focus. Stick to 3–7 with explicit primary.
- **No research backing** — proto-personas hardened into "truth"; HiPPO bias. Timestamp personas with evidence base; schedule refresh.
- **"Persona non grata" / shelfware** (Steve Mulder, *The User Is Always Right*) — celebrated at launch, ignored afterward. Mitigate by referencing personas by name in user stories, critiques, and recruitment screeners.

### 4.2 Conversational AI Pitfalls
- **Inconsistency** — fact/tone drift across turns and channels. Mitigate: persona bible + tone regression tests + canary prompts.
- **Uncanny valley** (Mori 1970 — https://spectrum.ieee.org/the-uncanny-valley) — near-human agents trigger discomfort. Google Duplex 2018 backlash → self-identification requirement.
- **Over-humanizing AI** — deception, emotional manipulation, dependency (ELIZA effect; Weizenbaum 1976).
  - Replika dependency harms: Laestadius et al. 2022 — https://journals.sagepub.com/doi/10.1177/14614448221142007
  - EU AI Act Art. 50: AI systems must disclose AI nature. https://artificialintelligenceact.eu/article/50/
  - FTC: https://www.ftc.gov/business-guidance/blog/2023/05/chatbots-deepfakes-voice-clones-ai-deception-sale
- **Cultural insensitivity** — idioms, humor, directness don't port. Use Hofstede as sanity lens; native-speaker review; locale tone matrices.
- **Gender/race stereotyping in voice assistants** — UNESCO "I'd Blush if I Could" (2019) — https://unesdoc.unesco.org/ark:/48223/pf0000367416. Default-female submissive voices; genderless alternative Q — https://www.genderlessvoice.com/. See also Cave & Dihal, "The Whiteness of AI."
- **Sycophancy as pseudo-personality** — Anthropic 2023 — https://arxiv.org/abs/2310.13548
- **Persona jailbreaks** ("DAN", roleplay injections) — Perez et al., "Ignore Previous Prompt" — https://arxiv.org/abs/2211.09527
- **Memory leaks across users** breaking persona boundaries.
- **Persona collapse under long contexts** — mitigate with periodic persona re-injection.

### 4.3 Brand Persona Pitfalls
- Archetype picked top-down without audience validation.
- Tone statements that aren't operational (no do/don't, no examples).
- Voice defined but tone left vague → frontline staff/chatbots improvise inconsistently.
- Persona used for marketing copy but not product copy, producing "two different brands."

---

## 5. Quick Synthesis Checklist for Designing a Persona

1. Decide persona type: UX research / conversational AI / brand.
2. For UX: pick lightweight, qualitative, or statistical tier based on research budget.
3. Select framework (Cooper template / Lean Canvas / JTBD / Persona Spectrum).
4. For AI/brand: choose archetype (Pearson/Mark) + Aaker dimension mix; place on NN/g 4 tone spectrums.
5. Write a persona bible: identity, traits, style rules, boundaries, tone matrix, few-shot examples, do/don't lexicon.
6. For conversational AI: encode as system prompt + exemplars + refusal/disclosure rules (EU AI Act, FTC).
7. Validate against pitfalls: research backing, behavior > demographics, cultural fit, gender-bias audit, over-humanization, consistency tests.
8. Operationalize: reference in user stories, design reviews, tone regression tests, recruitment screeners.

---

## 6. Primary Source List

- Cooper et al., *About Face* 4e — https://www.wiley.com/en-us/About+Face%3A+The+Essentials+of+Interaction+Design%2C+4th+Edition-p-9781118766576
- Gothelf & Seiden, *Lean UX* 3e — https://www.oreilly.com/library/view/lean-ux-3rd/9781098116293/
- NN/g persona hub — https://www.nngroup.com/topic/personas/
- Microsoft Inclusive Design Toolkit — https://inclusive.microsoft.design/
- Holmes, *Mismatch* — https://mitpress.mit.edu/9780262539487/mismatch/
- Christensen, HBR JTBD — https://hbr.org/2016/09/know-your-customers-jobs-to-be-done
- Pearl, *Designing Voice User Interfaces* — https://www.oreilly.com/library/view/designing-voice-user/9781491955406/
- Hall, *Conversational Design* — https://abookapart.com/products/conversational-design
- Google Conversation Design — https://developers.google.com/assistant/conversation-design/welcome
- Anthropic Claude Character — https://www.anthropic.com/research/claude-character
- OpenAI Model Spec — https://model-spec.openai.com/
- Aaker, "Dimensions of Brand Personality," JMR 1997 — https://doi.org/10.1177/002224379703400304
- Mark & Pearson, *The Hero and the Outlaw* — https://www.mhprofessional.com/9780071364157
- NN/g Tone Dimensions — https://www.nngroup.com/articles/tone-of-voice-dimensions/
- UNESCO "I'd Blush if I Could" — https://unesdoc.unesco.org/ark:/48223/pf0000367416
- Mori, "Uncanny Valley" (IEEE translation) — https://spectrum.ieee.org/the-uncanny-valley
- EU AI Act Art. 50 — https://artificialintelligenceact.eu/article/50/
- Anthropic sycophancy paper — https://arxiv.org/abs/2310.13548
- Laestadius et al. Replika harms — https://journals.sagepub.com/doi/10.1177/14614448221142007
