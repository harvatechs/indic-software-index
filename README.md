<div align="center">

![Indic Software Index](assets/isi-banner.png)

# Indic Software Index

**Discover software built in India.**

</div>

A nation reveals something of itself in the technology it creates. You can hear it in the languages a speech model understands and see it in the tools a shopkeeper uses to close the day's books. This community index traces those tools back to the people and teams who built them in India.

[Browse Directory](directory/README.md) · [Explore Builders](directory/builders/README.md) · [Collections](collections/README.md) · [Ecosystem Gaps](https://github.com/harvatechs/indic-software-index/issues) · [Download Data](dist/index.json) · [Suggest an Entry](https://github.com/harvatechs/indic-software-index/issues/new?template=suggest.yml)

We welcome independent makers, labs, public institutions and companies. Every listing links to primary or independent evidence of where the work happened. This is a growing, mixed-access directory — see [Eligibility & Methodology](docs/methodology.md) for inclusion rules.

**Index status:** 166 active software · 7 historical · 133 builders · Latest review: `2026-12-28`

---

## Contents

- [Why We Track Ecosystem Gaps](#why-we-track-ecosystem-gaps)
- [Highlights Across Sectors](#highlights-across-sectors)
- [Software by Category](#software-by-category)
  - [AI Models](#ai-models) (9)
  - [Language & Accessibility](#language--accessibility) (8)
  - [Communication](#communication) (9)
  - [Developer Tools](#developer-tools) (13)
  - [Cloud & Data](#cloud--data) (9)
  - [Operating Systems](#operating-systems) (6)
  - [Security](#security) (10)
  - [Productivity](#productivity) (6)
  - [Enterprise](#enterprise) (16)
  - [Finance](#finance) (11)
  - [Public Services](#public-services) (7)
  - [Education](#education) (8)
  - [Health](#health) (6)
  - [Agriculture](#agriculture) (6)
  - [Maps & Mobility](#maps--mobility) (6)
  - [Commerce](#commerce) (6)
  - [Media & Creative](#media--creative) (8)
  - [Games](#games) (8)
  - [Science & Engineering](#science--engineering) (9)
  - [Utilities](#utilities) (5)
- [Curated Collections](#curated-collections)
- [Historical Archive](#historical-archive)
- [Open Data & Exports](#open-data--exports)
- [Contributing](#contributing)
- [License](#license)

> **Reading a listing:** Each entry links to the official product homepage, its [Builder](directory/builders/README.md), an **Origin** source documenting India-based development, and a **Details** page with full citations, platforms, supported languages, and license provenance. Verified access labels (`open-source`, `open-weights`, `source-available`, `proprietary`) are shown only when supported by an explicit source.

## Why We Track Ecosystem Gaps

Historically, many of humanity's fastest technological leaps—from vehicles and aviation during the World Wars to modern frontier AI models and robotics—were funded and shaped around geopolitics, defence, and conflict rather than everyday human well-being.

We believe technology can be built differently: **innovation for mankind**.

Alongside cataloging what India has already built, this repository maintains **[20 category-by-category Gap & Backlog Issues](https://github.com/harvatechs/indic-software-index/issues)** for policymakers, researchers, founders, and open-source contributors. Each issue documents both:

- **Structural ecosystem gaps** — areas where India currently lacks a strong, widely adopted indigenous product (such as an active microblogging/social network, open-source desktop office suites, indigenous web browsers, game engines, or open-source clinical/CAD tools).
- **Held or unindexed software** — promising projects awaiting primary engineering evidence or deeper corroboration.

By making these technological blind spots visible in the open, we invite builders and institutions to direct talent and public investment toward software that serves people first—across languages, classrooms, clinics, farms, and small businesses.

## Highlights Across Sectors

- **[Airavata](https://github.com/AI4Bharat/IndicInstruct)** — 7B Hindi instruction-tuned chat language model built by fine-tuning OpenHathi on the IndicInstruct dataset. · [AI4Bharat](directory/builders/README.md#ai4bharat) · `open-source` · [Origin](https://github.com/AI4Bharat/IndicInstruct) · [Details](directory/details/airavata.md)
- **[Aksharamukha](https://www.aksharamukha.com/)** — Script converter and transliteration tool supporting 120 Indic and related scripts and 21 romanization schemes. · [Vinod Rajan](directory/builders/README.md#vinod-rajan) · `open-source` · [Origin](https://github.com/virtualvinodh/aksharamukha) · [Details](directory/details/aksharamukha.md)
- **[Arattai](https://www.arattai.in/)** — Send messages, share files and make voice or video calls. · [Zoho](directory/builders/README.md#zoho) · [Origin](https://upstox.com/news/business-news/latest-updates/zoho-founder-sridhar-vembu-sets-record-straight-on-arattai-data-hosting-and-development/article-182222/) · [Details](directory/details/arattai.md)
- **[Appsmith](https://www.appsmith.com/)** — Build internal tools, admin panels, and workflows on top of databases and APIs using drag-and-drop widgets and JavaScript. · [Appsmith](directory/builders/README.md#appsmith) · `open-source` · [Origin](https://mith.tech/blog/open-source-retool-alternative) · [Details](directory/details/appsmith.md)
- **[Acceldata](https://www.acceldata.io/)** — Monitor data quality, pipelines, and compute costs across hybrid cloud data and AI platforms. · [Acceldata](directory/builders/README.md#acceldata) · [Origin](https://www.acceldata.io/newsroom/acceldata-open-sources-data-platform-and-data-observability-libraries) · [Details](directory/details/acceldata.md)
- **[BharOS](https://jandkops.in/)** — Operate an Android-based mobile operating system designed for privacy and security in government and enterprise deployments. · [JandK Operations Private Limited](directory/builders/README.md#jandk-operations-private-limited) · `proprietary` · [Origin](https://www.iitm.ac.in/happenings/press-releases-and-coverages/iit-madras-incubated-firm-develops-indigenous-atmanirbhar) · [Details](directory/details/bharos.md)
- **[Appknox](https://www.appknox.com/)** — Scan compiled Android and iOS mobile apps for security vulnerabilities using binary SAST, real-device DAST, API testing, and app store monitoring. · [Appknox](directory/builders/README.md#appknox) · [Origin](https://www.appknox.com/about-us) · [Details](directory/details/appknox.md)
- **[Hiver](https://hiverhq.com/)** — Shared-inbox and AI-powered customer service platform integrated with Gmail. · [Hiver](directory/builders/README.md#hiver) · [Origin](https://en.wikipedia.org/wiki/Hiver_(company)) · [Details](directory/details/hiver.md)
- **[Darwinbox](https://darwinbox.com/)** — Enterprise human capital management suite covering core HR, payroll, recruitment, attendance, and HR service delivery. · [Darwinbox](directory/builders/README.md#darwinbox) · `proprietary` · [Origin](https://techcrunch.com/2019/09/25/india-darwinbox-raises-15m-to-bring-hr-tech-platform-to-more-asian-markets/) · [Details](directory/details/darwinbox.md)
- **[BHIM](https://www.bhimupi.org.in/)** — Send and receive instant bank-to-bank payments using India's Unified Payments Interface (UPI). · [National Payments Corporation of India](directory/builders/README.md#national-payments-corporation-of-india) · `proprietary` · [Origin](https://www.bhimupi.org.in/) · [Details](directory/details/bhim.md)
- **[Aadhaar](https://play.google.com/store/apps/details?id=in.gov.uidai.pehchaan&hl=en_IN)** — Official UIDAI mobile app with face authentication, selective credential sharing, biometric locking, and Aadhaar updates. · [Unique Identification Authority of India (UIDAI)](directory/builders/README.md#unique-identification-authority-of-india-uidai) · [Origin](https://uidai.gov.in/ml/how-to-videos?page=7&limit=8) · [Details](directory/details/aadhaar-app.md)
- **[DIKSHA](https://diksha.gov.in/)** — India's national digital education platform for school teachers and students, providing QR-coded textbooks, courses, and assessments. · [NCERT](directory/builders/README.md#ncert), [EkStep Foundation](directory/builders/README.md#ekstep-foundation) · [Origin](https://ciet.ncert.gov.in/storage/app/public/files/14/nishtha-resources/NISHTHA_3.0_(FLN)_SoP.pdf) · [Details](directory/details/diksha.md)
- **[Aarogya Setu 2.0](https://play.google.com/store/apps/details?id=nic.goi.aarogyasetu&hl=en_IN)** — National personal health record and ABDM gateway app for ABHA creation, hospital QR OPD registration, and consent-based record sharing. · [National Health Authority (NHA)](directory/builders/README.md#national-health-authority-nha), [National Informatics Centre](directory/builders/README.md#national-informatics-centre) · [Origin](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2278988&reg=3&lang=1) · [Details](directory/details/aarogya-setu.md)
- **[Cropin Cloud](https://www.cropin.com/)** — Enterprise agritech SaaS and AI intelligence platform combining field records, satellite imagery, and crop models. · [Cropin Technology Solutions](directory/builders/README.md#cropin-technology-solutions) · [Origin](https://www.cropin.com/) · [Details](directory/details/cropin.md)
- **[Chalo](https://chalo.com/)** — Live city bus tracking, crowd indicator, mobile bus tickets/passes, and smart card transit app across Indian cities. · [Chalo Mobility Private Limited](directory/builders/README.md#chalo-mobility-private-limited) · [Origin](https://chalo.com/) · [Details](directory/details/chalo.md)
- **[Dukaan](https://mydukaan.io/about)** — Online store builder and e-commerce platform with themes, UPI/COD checkout, delivery integrations, and inventory tools. · [Dukaan](directory/builders/README.md#dukaan) · `proprietary` · [Origin](https://mydukaan.io/about) · [Details](directory/details/dukaan.md)
- **[Anek](https://fonts.google.com/specimen/Anek+Devanagari)** — Open-source variable multi-script type family supporting nine Indian scripts and Latin across weight and width axes. · [Ek Type](directory/builders/README.md#ek-type) · `open-source` · [Origin](https://fonts.google.com/specimen/Anek+Devanagari) · [Details](directory/details/anek.md)
- **[Asura: Vengeance Edition](https://store.steampowered.com/app/524640/Asura_Vengeance_Edition/)** — Top-down hack-and-slash action roguelike inspired by Indian mythology featuring a procedural skill tree. · [Ogre Head Studio](directory/builders/README.md#ogre-head-studio) · [Origin](https://store.steampowered.com/app/524640/Asura_Vengeance_Edition/) · [Details](directory/details/asura-vengeance-edition.md)
- **[Bhoonidhi](https://bhoonidhi.nrsc.gov.in/)** — ISRO's Earth observation data hub and API for browsing, visualizing, and ordering remote sensing data from 47 satellites. · [National Remote Sensing Centre (ISRO)](directory/builders/README.md#national-remote-sensing-centre-isro) · `proprietary` · [Origin](https://bhoonidhi.nrsc.gov.in/) · [Details](directory/details/bhoonidhi.md)
- **[Bobble AI Keyboard](https://www.bobble.ai/)** — Multilingual AI keyboard supporting 22 official Indian languages with transliteration, swipe typing, voice input, and stickers. · [Bobble AI](directory/builders/README.md#bobble-ai) · [Origin](https://indiaai.gov.in/startup/bobble-ai) · [Details](directory/details/bobble-ai-keyboard.md)

---

## Software by Category

### AI Models

_Foundation models, speech models, translation models, and domain-specific AI checkpoints._ · [Category page](directory/categories/ai-models.md)

- **[Airavata](https://github.com/AI4Bharat/IndicInstruct)** — 7B Hindi instruction-tuned chat language model built by fine-tuning OpenHathi on the IndicInstruct dataset. · [AI4Bharat](directory/builders/README.md#ai4bharat) · `open-source` · [Origin](https://github.com/AI4Bharat/IndicInstruct) · [Details](directory/details/airavata.md)
- **[Indic Parler-TTS](https://ai4bharat.iitm.ac.in/areas/model/TTS/Indic%20Parler%20TTS/)** — Converts text in 20 Indic languages and Indian English into controllable speech using natural-language captions for speaker, pitch, pace, and emotion. · [AI4Bharat](directory/builders/README.md#ai4bharat) · `open-source` · [Origin](https://ai4bharat.iitm.ac.in/areas/model/TTS/Indic%20Parler%20TTS/) · [Details](directory/details/indic-parler-tts.md)
- **[IndicConformer](https://github.com/AI4Bharat/IndicConformerASR)** — Hybrid CTC-RNNT Conformer automatic speech recognition model suite for all 22 official Indian languages. · [AI4Bharat](directory/builders/README.md#ai4bharat) · `open-source` · [Origin](https://github.com/AI4Bharat/IndicConformerASR) · [Details](directory/details/indicconformer.md)
- **[IndicTrans2](https://ai4bharat.iitm.ac.in/areas/model/NMT/IndicTrans2)** — Translate text across all 22 scheduled Indian languages and English. · [AI4Bharat](directory/builders/README.md#ai4bharat) · `open-source` · [Origin](https://ai4bharat.iitm.ac.in/areas/model/NMT/IndicTrans2) · [Details](directory/details/indictrans2.md)
- **[Krutrim-2](https://github.com/ola-krutrim/Krutrim-2-12B)** — 12-billion-parameter multilingual language model based on Mistral-NeMo architecture for English and Indian languages. · [Krutrim AI Labs](directory/builders/README.md#krutrim-ai-labs) · `source-available` · [Origin](https://github.com/ola-krutrim/Krutrim-2-12B) · [Details](directory/details/krutrim-2.md)
- **[Param-1](https://bharatgen.com/blogs/param-revolutionizing-ai-for-india/)** — 2.9-billion-parameter bilingual Hindi-English causal language model trained from scratch under the BharatGen programme. · [BharatGen](directory/builders/README.md#bharatgen) · `open-source` · [Origin](https://bharatgen.com/blogs/param-revolutionizing-ai-for-india/) · [Details](directory/details/param-1.md)
- **[Sarvam 105B](https://www.sarvam.ai/blogs/sarvam-30b-105b)** — A reasoning model for language tasks, including work in Indian languages. · [Sarvam AI](directory/builders/README.md#sarvam-ai) · [Origin](https://www.sarvam.ai/blogs/sarvam-30b-105b) · [Details](directory/details/sarvam-105b.md)
- **[Sarvam 30B](https://huggingface.co/sarvamai/sarvam-30b)** — 30-billion-parameter Mixture-of-Experts reasoning language model supporting English and Indian languages. · [Sarvam AI](directory/builders/README.md#sarvam-ai) · `open-source` · [Origin](https://www.sarvam.ai/blogs/sarvam-30b-105b) · [Details](directory/details/sarvam-30b.md)
- **[Sarvam-1](https://www.sarvam.ai/blogs/sarvam-1)** — Generates text completions in 10 Indian languages and English using a 2B-parameter base model with a custom Indic tokenizer for efficient inference and fine-tuning. · [Sarvam AI](directory/builders/README.md#sarvam-ai) · `source-available` · [Origin](https://www.sarvam.ai/blogs/sarvam-1) · [Details](directory/details/sarvam-1.md)

[↑ Back to contents](#contents)

### Language & Accessibility

_Indian language keyboards, transliteration, screen readers, and assistive software._ · [Category page](directory/categories/language-accessibility.md)

- **[Aksharamukha](https://www.aksharamukha.com/)** — Script converter and transliteration tool supporting 120 Indic and related scripts and 21 romanization schemes. · [Vinod Rajan](directory/builders/README.md#vinod-rajan) · `open-source` · [Origin](https://github.com/virtualvinodh/aksharamukha) · [Details](directory/details/aksharamukha.md)
- **[Baraha](https://www.baraha.com/)** — Provides phonetic, Brhkbd, and Inscript typing, word processing, and system-wide IME support for Indian language scripts on Windows. · [Baraha](directory/builders/README.md#baraha) · `proprietary` · [Origin](https://en.wikipedia.org/wiki/Baraha) · [Details](directory/details/baraha.md)
- **[BHASHINI](https://bhashini.gov.in/)** — National public digital platform providing APIs and applications for Indian-language translation, speech recognition, and text-to-speech. · [Digital India BHASHINI Division](directory/builders/README.md#digital-india-bhashini-division) · [Origin](https://bhashini.gov.in/) · [Details](directory/details/bhashini.md)
- **[Chitralekha](https://github.com/AI4Bharat/Chitralekha)** — Open-source video transcreation platform for Indic languages supporting transcription, translation, subtitling, and voice-over. · [AI4Bharat](directory/builders/README.md#ai4bharat) · `open-source` · [Origin](https://github.com/AI4Bharat/Chitralekha) · [Details](directory/details/chitralekha.md)
- **[GoVarnam](https://varnamproject.com/)** — Transliterates phonetic Latin input offline into Indian language scripts with adaptive word learning across desktop input methods and APIs. · [Varnamproject](directory/builders/README.md#varnamproject) · `open-source` · [Origin](https://www.fossradar.dev/projects/govarnam) · [Details](directory/details/govarnam.md)
- **[IndicXlit](https://github.com/AI4Bharat/IndicXlit)** — 11M-parameter transformer transliteration model supporting Roman-to-native and native-to-Roman conversion across 21 Indic languages. · [AI4Bharat](directory/builders/README.md#ai4bharat) · `open-source` · [Origin](https://github.com/AI4Bharat/IndicXlit) · [Details](directory/details/indicxlit.md)
- **[Shoonya](https://github.com/AI4Bharat/Shoonya)** — Open-source data annotation and labeling platform built to curate multilingual Indic datasets at scale. · [AI4Bharat](directory/builders/README.md#ai4bharat) · `open-source` · [Origin](https://github.com/AI4Bharat/Shoonya) · [Details](directory/details/shoonya.md)
- **[Swarachakra](https://github.com/IDC-IITBombay/swarachakra-android)** — Type Indian scripts on Android touchscreens using a phonetic consonant-and-matra wheel. · [IDC School of Design, IIT Bombay](directory/builders/README.md#idc-school-of-design-iit-bombay) · `open-source` · [Origin](https://www.idc.iitb.ac.in/) · [Details](directory/details/swarachakra.md)

[↑ Back to contents](#contents)

### Communication

_Messaging, voice and video calling, team chat, and email clients._ · [Category page](directory/categories/communication.md)

- **[Arattai](https://www.arattai.in/)** — Send messages, share files and make voice or video calls. · [Zoho](directory/builders/README.md#zoho) · [Origin](https://upstox.com/news/business-news/latest-updates/zoho-founder-sridhar-vembu-sets-record-straight-on-arattai-data-hosting-and-development/article-182222/) · [Details](directory/details/arattai.md)
- **[Elyments](https://www.elyments.com/)** — Privacy-focused messaging, voice and video calling, and social feed super-app with Indian data hosting and regional language support. · [Sumeru Software Solutions](directory/builders/README.md#sumeru-software-solutions) · `proprietary` · [Origin](https://www.elyments.com/) · [Details](directory/details/elyments.md)
- **[Exotel](https://exotel.com/about-us/)** — Routes business voice calls, IVR workflows, messaging, virtual contact centers, and AI voice/chat agents over cloud telephony APIs. · [Exotel Techcom Pvt. Ltd.](directory/builders/README.md#exotel-techcom-pvt-ltd) · [Origin](https://exotel.com/about-us/) · [Details](directory/details/exotel.md)
- **[Flock](https://www.flock.com/)** — Enterprise team messenger and collaboration platform with channels, video conferencing, file sharing, and shared to-dos. · [Flock](directory/builders/README.md#flock) · [Origin](https://m.economictimes.com/small-biz/money/bhavin-turakhia-invests-25-mn-in-enterprise-messenger-flock-for-expansion/articleshow/57654006.cms) · [Details](directory/details/flock.md)
- **[JioChat](https://www.jio.com/apps/jiochat/)** — Multilingual messaging and video calling application supporting 10 Indian languages. · [Jio Platforms](directory/builders/README.md#jio-platforms) · [Origin](https://en.wikipedia.org/wiki/Jio_Platforms) · [Details](directory/details/jiochat.md)
- **[Oh Mynaa](https://ohmynaa.com/)** — Microblogging and community platform organized by place and topic, with posts, Spaces, Communities, Jobs, Reads, Haat, Marketplace, Launches, and Games in 13 languages. · [Oh Mynaa](directory/builders/README.md#oh-mynaa) · `proprietary` · [Origin](https://ohmynaa.com/about) · [Details](directory/details/oh-mynaa.md)
- **[Pepul](https://www.pepul.com/)** — Interest-based social networking and community platform featuring feeds, stories, short videos, dual-camera Pepul Now, and creator monetization. · [Pepul](directory/builders/README.md#pepul) · `proprietary` · [Origin](https://www.pepul.com/) · [Details](directory/details/pepul.md)
- **[Sandes](https://www.sandes.gov.in/)** — Send encrypted instant messages, files, and voice or video calls on government-hosted infrastructure. · [National Informatics Centre](directory/builders/README.md#national-informatics-centre) · `proprietary` · [Origin](https://www.sandes.gov.in/) · [Details](directory/details/sandes.md)
- **[Zoho Cliq](https://www.zoho.com/cliq/)** — Team chat, channels, voice/video calling, and workflow automation platform for businesses. · [Zoho](directory/builders/README.md#zoho) · [Origin](https://www.indiatoday.in/business/story/zoho-made-in-india-founder-sridhar-vembu-arattai-free-of-cost-whatsapp-competition-2795665-2025-09-30) · [Details](directory/details/zoho-cliq.md)

[↑ Back to contents](#contents)

### Developer Tools

_API clients, low-code builders, CLIs, testing frameworks, and SDKs._ · [Category page](directory/categories/developer-tools.md)

- **[Appsmith](https://www.appsmith.com/)** — Build internal tools, admin panels, and workflows on top of databases and APIs using drag-and-drop widgets and JavaScript. · [Appsmith](directory/builders/README.md#appsmith) · `open-source` · [Origin](https://mith.tech/blog/open-source-retool-alternative) · [Details](directory/details/appsmith.md)
- **[BrowserStack](https://www.browserstack.com/company)** — Cloud-based software testing platform giving developers access to real browsers and mobile devices for manual, automated, visual, and accessibility testing. · [BrowserStack](directory/builders/README.md#browserstack) · [Origin](https://en.wikipedia.org/wiki/BrowserStack) · [Details](directory/details/browserstack.md)
- **[Bruno](https://www.usebruno.com/)** — Store and run API collections offline using plain-text .bru files versioned directly in Git. · [Anoop M D](directory/builders/README.md#anoop-m-d) · `open-source` · [Origin](https://www.usebruno.com/) · [Details](directory/details/bruno.md)
- **[DronaHQ](https://www.dronahq.com/)** — Build enterprise internal tools, web and mobile apps, and governed AI agents with a low-code visual studio. · [DronaHQ](directory/builders/README.md#dronahq) · [Origin](https://www.dronahq.com/about/) · [Details](directory/details/dronahq.md)
- **[Hoppscotch](https://hoppscotch.io/)** — Build, test, and debug HTTP, GraphQL, and WebSocket APIs in a lightweight open-source workspace. · [Hoppscotch](directory/builders/README.md#hoppscotch) · `open-source` · [Origin](https://hoppscotch.io/) · [Details](directory/details/hoppscotch.md)
- **[Hyperswitch](https://hyperswitch.io/about)** — Open-source, modular payment orchestration platform written in Rust providing unified routing, vaulting, reconciliation, and processor integrations. · [Juspay](directory/builders/README.md#juspay) · `open-source` · [Origin](https://hyperswitch.io/about) · [Details](directory/details/hyperswitch.md)
- **[Keploy](https://keploy.io/)** — Record real API calls, database queries, and streaming traffic via eBPF and replay them as automated integration tests and mocks. · [Keploy](directory/builders/README.md#keploy) · `open-source` · [Origin](https://www.indianstartuptimes.com/startup-deep-dive/keploy-deep-dive/) · [Details](directory/details/keploy.md)
- **[Peerlist](https://peerlist.io/)** — Professional network, proof-of-work portfolio, and product launchpad built for software developers, designers, and independent builders. · [Peerlist](directory/builders/README.md#peerlist) · `proprietary` · [Origin](https://www.cbinsights.com/company/peerlist) · [Details](directory/details/peerlist.md)
- **[Plane](https://plane.so/)** — Track issues, manage sprints, and coordinate software projects with a self-hostable open-source project management suite. · [Plane](directory/builders/README.md#plane) · `open-source` · [Origin](https://tracxn.com/d/companies/plane/__OjXBhlsZqjglanUr7xsV_SOfaNnAto1vJIWKkZCDHus) · [Details](directory/details/plane.md)
- **[TechProductIndia](https://techproductindia.com/)** — Product discovery directory and launchpad built for showcasing Indian-made SaaS, mobile apps, and AI tools. · [Desisle](directory/builders/README.md#desisle) · `proprietary` · [Origin](https://techproductindia.com/about) · [Details](directory/details/techproductindia.md)
- **[Testsigma](https://testsigma.com/)** — Automate web, mobile, API, and desktop software testing with an open-source and AI-assisted quality engineering platform. · [Testsigma](directory/builders/README.md#testsigma) · `open-source` · [Origin](https://github.com/testsigmahq/testsigma) · [Details](directory/details/testsigma.md)
- **[ToolJet](https://tooljet.com/)** — Build and deploy internal business applications, dashboards, and AI agent workflows using visual builders and code. · [ToolJet](directory/builders/README.md#tooljet) · `open-source` · [Origin](https://medium.com/january-capital/our-investment-in-tooljet-cf16614ae441) · [Details](directory/details/tooljet.md)
- **[VWO](https://wingify.com/)** — Digital experimentation, A/B testing, feature flagging, and behavioral analytics platform built by Wingify. · [Wingify](directory/builders/README.md#wingify) · `proprietary` · [Origin](https://wingify.com/company/about-us/) · [Details](directory/details/vwo.md)

[↑ Back to contents](#contents)

### Cloud & Data

_Databases, observability platforms, object storage, and backend infrastructure._ · [Category page](directory/categories/cloud-data.md)

- **[Acceldata](https://www.acceldata.io/)** — Monitor data quality, pipelines, and compute costs across hybrid cloud data and AI platforms. · [Acceldata](directory/builders/README.md#acceldata) · [Origin](https://www.acceldata.io/newsroom/acceldata-open-sources-data-platform-and-data-observability-libraries) · [Details](directory/details/acceldata.md)
- **[Devtron](https://devtron.ai/)** — Deploy, monitor, and manage Kubernetes applications and GitOps CI/CD pipelines from a unified dashboard. · [Devtron](directory/builders/README.md#devtron) · `open-source` · [Origin](https://github.com/devtron-labs) · [Details](directory/details/devtron.md)
- **[Hasura](https://hasura.io/)** — Generate instant, authorized GraphQL and federated data APIs over SQL, NoSQL, and warehouse databases. · [Hasura](directory/builders/README.md#hasura) · `open-source` · [Origin](https://www.forbesindia.com/article/take-one-big-story-of-the-day/daemon-demon-daredevilry-how-hasura-became-indias-first-opensource-unicorn/74257/1) · [Details](directory/details/hasura.md)
- **[Krutrim Cloud](https://www.olakrutrim.com/)** — AI cloud platform offering Indian-hosted GPU and CPU compute, storage, networking, and APIs for Indian-language and frontier AI models. · [Krutrim AI Labs](directory/builders/README.md#krutrim-ai-labs) · `proprietary` · [Origin](https://www.olakrutrim.com/) · [Details](directory/details/krutrim-cloud.md)
- **[Last9](https://last9.io/)** — Correlate high-cardinality metrics, logs, traces, and profiles for cloud-native systems and AI workloads. · [Last9](directory/builders/README.md#last9) · [Origin](https://last9.io/blog/one-year-at-last9/) · [Details](directory/details/last9.md)
- **[LitmusChaos](https://litmuschaos.io/)** — CNCF-hosted open-source chaos engineering platform for running controlled fault-injection experiments on Kubernetes and cloud-native infrastructure. · [ChaosNative](directory/builders/README.md#chaosnative) · `open-source` · [Origin](https://www.parthgoswami.com/contributorblog_9/) · [Details](directory/details/litmuschaos.md)
- **[OLake](https://olake.io/)** — Replicate databases, Kafka streams, and object storage into Apache Iceberg tables and maintain lakehouse storage. · [Datazip](directory/builders/README.md#datazip) · `open-source` · [Origin](https://inc42.com/person/rohan-khameshra/) · [Details](directory/details/olake.md)
- **[SCIKIQ](https://scikiq.com/)** — No-code, AI-native enterprise data lakehouse, data hub, and governance platform for unifying siloed enterprise data. · [SCIKIQ](directory/builders/README.md#scikiq) · `proprietary` · [Origin](https://scikiq.com/) · [Details](directory/details/scikiq.md)
- **[SigNoz](https://signoz.io/)** — Monitor logs, metrics, and distributed traces using an OpenTelemetry-native observability platform. · [SigNoz](directory/builders/README.md#signoz) · `open-source` · [Origin](https://signoz.io/) · [Details](directory/details/signoz.md)

[↑ Back to contents](#contents)

### Operating Systems

_Linux distributions, mobile operating systems, and embedded system software._ · [Category page](directory/categories/operating-systems.md)

- **[BharOS](https://jandkops.in/)** — Operate an Android-based mobile operating system designed for privacy and security in government and enterprise deployments. · [JandK Operations Private Limited](directory/builders/README.md#jandk-operations-private-limited) · `proprietary` · [Origin](https://www.iitm.ac.in/happenings/press-releases-and-coverages/iit-madras-incubated-firm-develops-indigenous-atmanirbhar) · [Details](directory/details/bharos.md)
- **[BOSS GNU/Linux](https://bosslinux.in/)** — Run a Debian-derived Linux operating system localized for Indian languages and public-sector deployments. · [Centre for Development of Advanced Computing](directory/builders/README.md#centre-for-development-of-advanced-computing) · `open-source` · [Origin](https://bosslinux.in/) · [Details](directory/details/boss-linux.md)
- **[Garuda Linux](https://garudalinux.org/)** — Run a rolling-release, Arch Linux-based desktop operating system featuring Btrfs snapshots and GUI system management tools. · [Garuda Linux Team](directory/builders/README.md#garuda-linux-team) · `open-source` · [Origin](https://en.wikipedia.org/wiki/Garuda_Linux) · [Details](directory/details/garuda-linux.md)
- **[KITE GNU/Linux](https://kite.kerala.gov.in/KITE/index.php/welcome/downloads)** — Ubuntu-based educational GNU/Linux distribution customized by Kerala's KITE agency with over 125 free software learning, coding, AI, and Malayalam computing tools for public schools. · [Kerala Infrastructure and Technology for Education (KITE)](directory/builders/README.md#kerala-infrastructure-and-technology-for-education-kite) · `open-source` · [Origin](https://kite.kerala.gov.in/KITE/index.php/welcome/downloads) · [Details](directory/details/kite-gnu-linux.md)
- **[Maya OS](https://www.dodmod.gov.in/static/uploads/2026/09/a7246d934eda1e2d031293822d4a323f.pdf)** — Operate a hardened Ubuntu-based Linux distribution with Chakravyuh endpoint protection for Indian Ministry of Defence systems. · [Defence Research and Development Organisation](directory/builders/README.md#defence-research-and-development-organisation), [Centre for Development of Advanced Computing](directory/builders/README.md#centre-for-development-of-advanced-computing), [National Informatics Centre](directory/builders/README.md#national-informatics-centre) · [Origin](https://www.dodmod.gov.in/static/uploads/2026/09/a7246d934eda1e2d031293822d4a323f.pdf) · [Details](directory/details/maya-os.md)
- **[PrimeOS](https://www.primebook.in/primeos)** — Run Android and select Linux applications in a multi-window desktop environment with agentic AI on Primebook laptops. · [Floydwiz Technologies Pvt Ltd](directory/builders/README.md#floydwiz-technologies-pvt-ltd) · `proprietary` · [Origin](https://www.primebook.in/blog/chromeos-vs-primeos-whats-the-difference) · [Details](directory/details/primeos.md)

[↑ Back to contents](#contents)

### Security

_Endpoint protection, authentication, privacy utilities, and defensive security tools._ · [Category page](directory/categories/security.md)

- **[Appknox](https://www.appknox.com/)** — Scan compiled Android and iOS mobile apps for security vulnerabilities using binary SAST, real-device DAST, API testing, and app store monitoring. · [Appknox](directory/builders/README.md#appknox) · [Origin](https://www.appknox.com/about-us) · [Details](directory/details/appknox.md)
- **[Beagle Security](https://beaglesecurity.com/)** — Run automated, AI-assisted penetration tests on web applications, REST APIs, and GraphQL endpoints. · [Beagle Security](directory/builders/README.md#beagle-security) · [Origin](https://beaglesecurity.com/about) · [Details](directory/details/beagle-security.md)
- **[CloudSEK](https://www.cloudsek.com/)** — Detect cyber threats, brand impersonation, leaked credentials, and exposed AI and cloud attack surfaces using predictive threat intelligence. · [CloudSEK](directory/builders/README.md#cloudsek) · [Origin](https://www.cloudsek.com/company/about-us) · [Details](directory/details/cloudsek.md)
- **[Ente Auth](https://ente.io/auth/)** — Cross-platform open-source two-factor authentication (2FA) app with audited end-to-end encrypted cloud backups and offline mode. · [Ente](directory/builders/README.md#ente) · `open-source` · [Origin](https://founderspec.com/breakdowns/ente) · [Details](directory/details/ente-auth.md)
- **[Kavach](https://kavach.mail.gov.in/)** — Authenticate logins to Indian government @gov.in and @nic.in email and IT systems using push notifications and time-based OTPs. · [National Informatics Centre](directory/builders/README.md#national-informatics-centre) · [Origin](https://play.google.com/store/apps/details?id=com.gov.in&hl=en_IN) · [Details](directory/details/kavach.md)
- **[Keyshade](https://keyshade.io/)** — Open-source secret and configuration management platform with public-key encryption, real-time syncing, RBAC, and versioning. · [Keyshade](directory/builders/README.md#keyshade) · `open-source` · [Origin](https://github.com/keyshade-xyz/keyshade) · [Details](directory/details/keyshade.md)
- **[Quick Heal](https://www.quickheal.com/)** — Protect Windows, macOS, and Android devices against malware, ransomware, and phishing. · [Quick Heal Technologies](directory/builders/README.md#quick-heal-technologies) · `proprietary` · [Origin](https://www.quickheal.com/) · [Details](directory/details/quick-heal.md)
- **[Scrut Automation](https://www.scrut.io/)** — AI-powered GRC and compliance automation platform for SOC 2, ISO 27001, GDPR, HIPAA, PCI DSS, and India's DPDP Act. · [Scrut Automation](directory/builders/README.md#scrut-automation) · `proprietary` · [Origin](https://www.scrut.io/company/about-us) · [Details](directory/details/scrut-automation.md)
- **[Seqrite](https://www.seqrite.com/)** — Manage enterprise endpoint protection, EDR, XDR, zero-trust network access, mobile device management, and data privacy. · [Quick Heal Technologies Limited](directory/builders/README.md#quick-heal-technologies-limited) · [Origin](https://www.seqrite.com/about/) · [Details](directory/details/seqrite.md)
- **[Sprinto](https://sprinto.com/)** — Security and compliance automation platform supporting continuous monitoring and audit readiness for SOC 2, ISO 27001, GDPR, and HIPAA. · [Sprinto](directory/builders/README.md#sprinto) · `proprietary` · [Origin](https://www.elevationcapital.com/portfolio/sprinto) · [Details](directory/details/sprinto.md)

[↑ Back to contents](#contents)

### Productivity

_Word processors, spreadsheets, note-taking, and personal workflow tools._ · [Category page](directory/categories/productivity.md)

- **[Hiver](https://hiverhq.com/)** — Shared-inbox and AI-powered customer service platform integrated with Gmail. · [Hiver](directory/builders/README.md#hiver) · [Origin](https://en.wikipedia.org/wiki/Hiver_(company)) · [Details](directory/details/hiver.md)
- **[Zoho Mail](https://www.zoho.com/mail/)** — Ad-free business email hosting and webmail service with calendar, tasks, and admin controls. · [Zoho](directory/builders/README.md#zoho) · [Origin](https://www.indiatoday.in/business/story/zoho-made-in-india-founder-sridhar-vembu-arattai-free-of-cost-whatsapp-competition-2795665-2025-09-30) · [Details](directory/details/zoho-mail.md)
- **[Zoho Notebook](https://www.zoho.com/notebook/)** — Cross-platform note-taking application with card-based notebooks supporting text, audio, photo, and checklist notes. · [Zoho](directory/builders/README.md#zoho) · [Origin](https://www.indiatoday.in/business/story/zoho-made-in-india-founder-sridhar-vembu-arattai-free-of-cost-whatsapp-competition-2795665-2025-09-30) · [Details](directory/details/zoho-notebook.md)
- **[Zoho Sheet](https://www.zoho.com/sheet/)** — Cloud and cross-platform spreadsheet application with real-time collaboration, data cleaning, and Zia AI analysis. · [Zoho](directory/builders/README.md#zoho) · [Origin](https://www.indiatoday.in/business/story/zoho-made-in-india-founder-sridhar-vembu-arattai-free-of-cost-whatsapp-competition-2795665-2025-09-30) · [Details](directory/details/zoho-sheet.md)
- **[Zoho WorkDrive](https://www.zoho.com/workdrive/)** — Online file management and content collaboration platform for teams. · [Zoho](directory/builders/README.md#zoho) · [Origin](https://www.indiatoday.in/business/story/zoho-made-in-india-founder-sridhar-vembu-arattai-free-of-cost-whatsapp-competition-2795665-2025-09-30) · [Details](directory/details/zoho-workdrive.md)
- **[Zoho Writer](https://www.zoho.com/writer/)** — Create, edit, and collaborate on documents with mail merge, automation, and offline sync. · [Zoho](directory/builders/README.md#zoho) · `proprietary` · [Origin](https://www.zoho.com/writer/) · [Details](directory/details/zoho-writer.md)

[↑ Back to contents](#contents)

### Enterprise

_ERP systems, accounting suites, CRM, and business operations platforms._ · [Category page](directory/categories/enterprise.md)

- **[Darwinbox](https://darwinbox.com/)** — Enterprise human capital management suite covering core HR, payroll, recruitment, attendance, and HR service delivery. · [Darwinbox](directory/builders/README.md#darwinbox) · `proprietary` · [Origin](https://techcrunch.com/2019/09/25/india-darwinbox-raises-15m-to-bring-hr-tech-platform-to-more-asian-markets/) · [Details](directory/details/darwinbox.md)
- **[ERPNext](https://erpnext.com/)** — Manage accounting, inventory, manufacturing, HR, and CRM in an open-source ERP suite. · [Frappe Technologies](directory/builders/README.md#frappe-technologies) · `open-source` · [Origin](https://erpnext.com/) · [Details](directory/details/erpnext.md)
- **[Frappe Framework](https://github.com/frappe/frappe)** — Full-stack low-code web application framework in Python and JavaScript powering ERPNext and business apps. · [Frappe Technologies](directory/builders/README.md#frappe-technologies) · `open-source` · [Origin](https://launchbase.in/articles/how-to-build-a-business-on-open-source-software-in-india) · [Details](directory/details/frappe-framework.md)
- **[Freshdesk](https://www.freshworks.com/freshdesk/)** — Cloud customer support and helpdesk ticketing software with omnichannel workflows and AI automation. · [Freshworks](directory/builders/README.md#freshworks) · `proprietary` · [Origin](https://www.freshworks.com/theworks/company-news/the-freshdesk-story/) · [Details](directory/details/freshdesk.md)
- **[Freshsales](https://www.freshworks.com/crm/sales/)** — Cloud sales CRM for lead management, deal pipelines, workflow automation, and omnichannel customer outreach. · [Freshworks](directory/builders/README.md#freshworks) · `proprietary` · [Origin](https://en.wikipedia.org/wiki/Freshworks) · [Details](directory/details/freshsales.md)
- **[greytHR](https://www.greythr.com/)** — Cloud HRMS and payroll software automating PF, ESI, PT, TDS, Form 16, leave, attendance, and employee self-service for Indian businesses. · [Greytip Software](directory/builders/README.md#greytip-software) · `proprietary` · [Origin](https://www.greythr.com/) · [Details](directory/details/greythr.md)
- **[Keka HR](https://www.keka.com/)** — Cloud HR and payroll platform covering attendance, leave, onboarding, performance management, and Indian statutory compliance. · [Keka HR](directory/builders/README.md#keka-hr) · `proprietary` · [Origin](https://en.wikipedia.org/wiki/Keka_HR) · [Details](directory/details/keka-hr.md)
- **[Kissflow](https://kissflow.com/)** — Low-code and no-code workflow automation and enterprise application platform for internal operations, approvals, and process governance. · [Kissflow](directory/builders/README.md#kissflow) · `proprietary` · [Origin](https://kissflow.com/) · [Details](directory/details/kissflow.md)
- **[myBillBook](https://mybillbook.in/)** — GST billing, invoicing, inventory tracking, e-way bill, and business accounting software built for Indian SMBs. · [FloBiz](directory/builders/README.md#flobiz) · `proprietary` · [Origin](https://www.elevationcapital.com/portfolio/flobiz) · [Details](directory/details/mybillbook.md)
- **[TallyPrime](https://tallysolutions.com/)** — Business management and accounting software for GST billing, inventory, banking, and statutory compliance. · [Tally Solutions](directory/builders/README.md#tally-solutions) · `proprietary` · [Origin](https://en.wikipedia.org/wiki/Tally_Solutions) · [Details](directory/details/tallyprime.md)
- **[Vyapar](https://vyaparapp.in/)** — GST billing, invoicing, inventory, and accounting application for Indian small and medium businesses. · [Simply Vyapar Apps](directory/builders/README.md#simply-vyapar-apps) · `proprietary` · [Origin](https://vyaparapp.in/contact-us) · [Details](directory/details/vyapar.md)
- **[Zoho Books](https://www.zoho.com/in/books/)** — Cloud accounting software for invoicing, expense tracking, banking, inventory, and GST compliance. · [Zoho](directory/builders/README.md#zoho) · `proprietary` · [Origin](https://en.wikipedia.org/wiki/Zoho_Corporation) · [Details](directory/details/zoho-books.md)
- **[Zoho Campaigns](https://www.zoho.com/campaigns/)** — Email and omnichannel marketing automation platform for newsletters, drip workflows, SMS, and WhatsApp campaigns. · [Zoho](directory/builders/README.md#zoho) · `proprietary` · [Origin](https://en.wikipedia.org/wiki/Zoho_Corporation) · [Details](directory/details/zoho-campaigns.md)
- **[Zoho CRM](https://www.zoho.com/en-in/crm/)** — Cloud customer relationship management platform for sales pipeline, lead management, and workflow automation. · [Zoho](directory/builders/README.md#zoho) · `proprietary` · [Origin](https://en.wikipedia.org/wiki/Zoho_Corporation) · [Details](directory/details/zoho-crm.md)
- **[Zoho Desk](https://www.zoho.com/en-in/desk/)** — Cloud customer service and helpdesk ticketing software with omnichannel support, self-service portals, and AI automation. · [Zoho](directory/builders/README.md#zoho) · `proprietary` · [Origin](https://en.wikipedia.org/wiki/Zoho_Corporation) · [Details](directory/details/zoho-desk.md)
- **[Zoho People](https://www.zoho.com/people/)** — Cloud HRMS covering employee records, attendance, leave management, onboarding, performance appraisals, and timesheets. · [Zoho](directory/builders/README.md#zoho) · `proprietary` · [Origin](https://en.wikipedia.org/wiki/Zoho_Corporation) · [Details](directory/details/zoho-people.md)

[↑ Back to contents](#contents)

### Finance

_Payment apps, brokerage platforms, banking tools, and financial infrastructure._ · [Category page](directory/categories/finance.md)

- **[BHIM](https://www.bhimupi.org.in/)** — Send and receive instant bank-to-bank payments using India's Unified Payments Interface (UPI). · [National Payments Corporation of India](directory/builders/README.md#national-payments-corporation-of-india) · `proprietary` · [Origin](https://www.bhimupi.org.in/) · [Details](directory/details/bhim.md)
- **[Cashfree Payments](https://www.cashfree.com/)** — Payment gateway, automated payouts, subscription billing, and API banking infrastructure for Indian and global businesses. · [Cashfree Payments](directory/builders/README.md#cashfree-payments) · `proprietary` · [Origin](https://www.ycombinator.com/companies/cashfree-payments) · [Details](directory/details/cashfree-payments.md)
- **[Chargebee](https://www.chargebee.com/)** — Subscription billing, recurring invoicing, usage-based metering, dunning, and revenue recognition platform for SaaS businesses. · [Chargebee](directory/builders/README.md#chargebee) · `proprietary` · [Origin](https://www.insightpartners.com/portfolio/chargebee/) · [Details](directory/details/chargebee.md)
- **[Clear](https://www.clear.in/)** — Enterprise tax and financial compliance platform covering GST returns, IRN e-invoicing, e-way bills, TDS, and income tax filing. · [Clear](directory/builders/README.md#clear) · `proprietary` · [Origin](https://www.ycombinator.com/companies/cleartax) · [Details](directory/details/clear.md)
- **[CRED](https://cred.club/)** — Members-only financial app for credit card bill payments, UPI, credit score tracking, and wealth management. · [Dreamplug Technologies](directory/builders/README.md#dreamplug-technologies) · [Origin](https://en.wikipedia.org/wiki/Cred_(company)) · [Details](directory/details/cred.md)
- **[Groww](https://groww.in/)** — Online investment and trading platform for stocks, direct mutual funds, ETFs, IPOs, and derivatives. · [Groww](directory/builders/README.md#groww) · [Origin](https://groww.in/blog/about-groww-founders-journey-investors-and-more) · [Details](directory/details/groww.md)
- **[Juspay](https://juspay.io/in)** — Payments orchestration, 1-click UPI checkout SDK, and reconciliation platform for enterprises and banks. · [Juspay](directory/builders/README.md#juspay) · [Origin](https://juspay.io/in) · [Details](directory/details/juspay.md)
- **[Paytm](https://paytm.com/)** — Digital payments, UPI transfers, bill recharge, merchant payment gateway, and ticketing application. · [One97 Communications](directory/builders/README.md#one97-communications) · [Origin](https://en.wikipedia.org/wiki/Paytm) · [Details](directory/details/paytm.md)
- **[PhonePe](https://www.phonepe.com/)** — UPI digital payments, bill payment, merchant POS, insurance, and investment mobile platform. · [PhonePe](directory/builders/README.md#phonepe) · [Origin](https://en.wikipedia.org/wiki/PhonePe) · [Details](directory/details/phonepe.md)
- **[Razorpay](https://razorpay.com/)** — Online payment gateway, payouts, business banking, and payroll software platform for Indian businesses. · [Razorpay](directory/builders/README.md#razorpay) · [Origin](https://razorpay.com/about/) · [Details](directory/details/razorpay.md)
- **[Zerodha Kite](https://zerodha.com/products/kite/)** — Web and mobile stock trading and investment platform with charting, order management, and Kite Connect APIs. · [Zerodha](directory/builders/README.md#zerodha) · `proprietary` · [Origin](https://kite.trade/docs/kite/) · [Details](directory/details/zerodha-kite.md)

[↑ Back to contents](#contents)

### Public Services

_Digital public infrastructure clients, citizen portals, and e-governance apps._ · [Category page](directory/categories/public-services.md)

- **[Aadhaar](https://play.google.com/store/apps/details?id=in.gov.uidai.pehchaan&hl=en_IN)** — Official UIDAI mobile app with face authentication, selective credential sharing, biometric locking, and Aadhaar updates. · [Unique Identification Authority of India (UIDAI)](directory/builders/README.md#unique-identification-authority-of-india-uidai) · [Origin](https://uidai.gov.in/ml/how-to-videos?page=7&limit=8) · [Details](directory/details/aadhaar-app.md)
- **[DigiLocker](https://www.digilocker.gov.in/)** — Access, store, and verify official government-issued digital documents and certificates. · [National e-Governance Division](directory/builders/README.md#national-e-governance-division) · `proprietary` · [Origin](https://www.digilocker.gov.in/) · [Details](directory/details/digilocker.md)
- **[eCourts Services](https://services.ecourts.gov.in/)** — Search case status, cause lists, and court orders across Indian district and taluka courts via web and mobile. · [e-Committee, Supreme Court of India](directory/builders/README.md#e-committee-supreme-court-of-india), [National Informatics Centre](directory/builders/README.md#national-informatics-centre) · [Origin](https://services.ecourts.gov.in/) · [Details](directory/details/ecourts-services.md)
- **[MOSIP](https://www.mosip.io/mosip_project)** — Open-source modular platform for governments to build and operate foundational national digital identity systems with biometric enrollment, ID issuance, and authentication. · [MOSIP (IIIT-Bangalore)](directory/builders/README.md#mosip-iiit-bangalore) · `open-source` · [Origin](https://www.mosip.io/mosip_project) · [Details](directory/details/mosip.md)
- **[MyGov](https://www.mygov.in/)** — Participatory governance platform enabling citizens to join discussions, tasks, polls, and consultations on Indian public policy. · [MyGov](directory/builders/README.md#mygov), [National Informatics Centre](directory/builders/README.md#national-informatics-centre) · [Origin](https://www.mygov.in/) · [Details](directory/details/mygov.md)
- **[NextGen mParivahan](https://parivahan.gov.in/)** — Access virtual driving licences, vehicle registration certificates, e-challans, and RTO transport services across India. · [National Informatics Centre](directory/builders/README.md#national-informatics-centre) · [Origin](https://parivahan.gov.in/) · [Details](directory/details/mparivahan.md)
- **[UMANG](https://web.umang.gov.in/)** — Unified portal and mobile app providing single-point access to central and state government services across India. · [National e-Governance Division](directory/builders/README.md#national-e-governance-division) · [Origin](https://web.umang.gov.in/) · [Details](directory/details/umang.md)

[↑ Back to contents](#contents)

### Education

_Learning platforms, digital textbooks, and open educational infrastructure._ · [Category page](directory/categories/education.md)

- **[DIKSHA](https://diksha.gov.in/)** — India's national digital education platform for school teachers and students, providing QR-coded textbooks, courses, and assessments. · [NCERT](directory/builders/README.md#ncert), [EkStep Foundation](directory/builders/README.md#ekstep-foundation) · [Origin](https://ciet.ncert.gov.in/storage/app/public/files/14/nishtha-resources/NISHTHA_3.0_(FLN)_SoP.pdf) · [Details](directory/details/diksha.md)
- **[e-Yantra IoT Platform](https://github.com/E-yantra/iot-platform)** — Open-source Java-based IoT device management and telemetry platform developed by e-Yantra for engineering institutes. · [e-Yantra, IIT Bombay](directory/builders/README.md#e-yantra-iit-bombay) · `open-source` · [Origin](https://github.com/E-yantra/iot-platform) · [Details](directory/details/e-yantra-iot-platform.md)
- **[National Digital Library of India](https://www.ndl.gov.in/)** — Single-window virtual repository and search portal providing free access to school, higher education, research, cultural, and judicial learning resources in Indian languages. · [Indian Institute of Technology Kharagpur](directory/builders/README.md#indian-institute-of-technology-kharagpur) · [Origin](https://www.ndl.gov.in/) · [Details](directory/details/ndli.md)
- **[OLabs](https://www.amrita.edu/project/online-labs/)** — Interactive school science, mathematics, and English virtual lab simulations aligned with NCERT/SCERT curricula for classes 9 to 12. · [Amrita CREATE & C-DAC Mumbai](directory/builders/README.md#amrita-create--c-dac-mumbai) · [Origin](https://www.amrita.edu/project/online-labs/) · [Details](directory/details/olabs.md)
- **[Spoken Tutorial](https://spoken-tutorial.org/)** — IIT Bombay open-source online learning and testing platform offering FOSS audio-video tutorials across 22 Indian languages. · [Spoken Tutorial Project, IIT Bombay](directory/builders/README.md#spoken-tutorial-project-iit-bombay) · `open-source` · [Origin](https://github.com/Spoken-tutorial/spoken-website) · [Details](directory/details/spoken-tutorial.md)
- **[Sunbird](https://www.sunbird.org/)** — Build and deploy population-scale digital learning, credentialing, and textbook platforms. · [EkStep Foundation](directory/builders/README.md#ekstep-foundation) · `open-source` · [Origin](https://www.sunbird.org/) · [Details](directory/details/sunbird.md)
- **[SWAYAM](https://swayam.gov.in/)** — Indian national MOOC platform delivering university, college, and teacher-training courses with academic credit transfer. · [Ministry of Education, Government of India](directory/builders/README.md#ministry-of-education-government-of-india) · [Origin](https://swayam.gov.in/about) · [Details](directory/details/swayam.md)
- **[Virtual Labs](https://www.vlab.co.in/)** — Remote-access and simulation-based science and engineering laboratory platform under the Ministry of Education's NMEICT. · [Ministry of Education, Government of India](directory/builders/README.md#ministry-of-education-government-of-india) · [Origin](https://www.vlab.co.in/) · [Details](directory/details/virtual-labs.md)

[↑ Back to contents](#contents)

### Health

_Telemedicine, hospital information systems, and clinical support software._ · [Category page](directory/categories/health.md)

- **[Aarogya Setu 2.0](https://play.google.com/store/apps/details?id=nic.goi.aarogyasetu&hl=en_IN)** — National personal health record and ABDM gateway app for ABHA creation, hospital QR OPD registration, and consent-based record sharing. · [National Health Authority (NHA)](directory/builders/README.md#national-health-authority-nha), [National Informatics Centre](directory/builders/README.md#national-informatics-centre) · [Origin](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2278988&reg=3&lang=1) · [Details](directory/details/aarogya-setu.md)
- **[Bahmni](https://www.bahmni.org/)** — Open-source hospital management system and electronic medical record (EMR) combining OpenMRS, OpenELIS, and ERP modules for low-resource clinics. · [Thoughtworks India](directory/builders/README.md#thoughtworks-india) · `open-source` · [Origin](https://www.bahmni.org/) · [Details](directory/details/bahmni.md)
- **[CARE](https://ohc.network/)** — Open-source FHIR-aligned hospital management, electronic medical record, TeleICU, and palliative care platform used by state health systems. · [Open Healthcare Network Foundation](directory/builders/README.md#open-healthcare-network-foundation) · `open-source` · [Origin](https://ohc.network/) · [Details](directory/details/care.md)
- **[eSanjeevani](https://esanjeevani.mohfw.gov.in/)** — Conduct remote doctor-to-patient and doctor-to-doctor telemedicine consultations across India. · [Centre for Development of Advanced Computing](directory/builders/README.md#centre-for-development-of-advanced-computing) · `proprietary` · [Origin](https://esanjeevani.mohfw.gov.in/) · [Details](directory/details/esanjeevani.md)
- **[Practo](https://www.practo.com/company/leadership)** — Healthcare appointment booking, clinic management (Practo Ray), and teleconsultation platform. · [Practo Technologies](directory/builders/README.md#practo-technologies) · [Origin](https://www.practo.com/company/leadership) · [Details](directory/details/practo.md)
- **[U-WIN](https://uwin.mohfw.gov.in/faq)** — National electronic immunization registry and vaccination scheduling portal for pregnant women and children under India's Universal Immunization Programme. · [Ministry of Health and Family Welfare (MoHFW)](directory/builders/README.md#ministry-of-health-and-family-welfare-mohfw) · [Origin](https://uwin.mohfw.gov.in/faq) · [Details](directory/details/u-win.md)

[↑ Back to contents](#contents)

### Agriculture

_Farmer advisory apps, weather tools, and agricultural registries._ · [Category page](directory/categories/agriculture.md)

- **[Cropin Cloud](https://www.cropin.com/)** — Enterprise agritech SaaS and AI intelligence platform combining field records, satellite imagery, and crop models. · [Cropin Technology Solutions](directory/builders/README.md#cropin-technology-solutions) · [Origin](https://www.cropin.com/) · [Details](directory/details/cropin.md)
- **[Damini](https://www.tropmet.res.in/28-Thunderstorm%20Dynamics-project)** — Real-time lightning monitoring and GPS-based alert mobile app for India warning users of strikes within 20–40 km. · [Indian Institute of Tropical Meteorology (IITM)](directory/builders/README.md#indian-institute-of-tropical-meteorology-iitm) · [Origin](https://www.tropmet.res.in/28-Thunderstorm%20Dynamics-project) · [Details](directory/details/damini.md)
- **[Kisan Sarathi](https://kisansarathi.in/)** — Multilingual agricultural advisory platform connecting farmers with Krishi Vigyan Kendra and ICAR scientists via web, app, and IVRS. · [Indian Council of Agricultural Research (ICAR)](directory/builders/README.md#indian-council-of-agricultural-research-icar), [Digital India Corporation (DIC)](directory/builders/README.md#digital-india-corporation-dic) · [Origin](https://kisansarathi.in/) · [Details](directory/details/kisan-sarathi.md)
- **[Kisan Suvidha](https://kisansuvidha.gov.in/)** — Unified farmer information portal and app covering PM-KISAN status, market prices, soil health cards, dealers, and agro-advisories. · [National Informatics Centre](directory/builders/README.md#national-informatics-centre) · [Origin](https://kisansuvidha.gov.in/) · [Details](directory/details/kisan-suvidha.md)
- **[Krishi Mapper](https://krishimapper.dac.gov.in/)** — Geospatial web and mobile application for geo-fencing agricultural land, geo-tagging assets, and monitoring farm schemes. · [Department of Agriculture & Farmers Welfare (MoA&FW)](directory/builders/README.md#department-of-agriculture--farmers-welfare-moafw) · [Origin](https://krishimapper.dac.gov.in/) · [Details](directory/details/krishi-mapper.md)
- **[Meghdoot](https://www.icrisat.org/)** — Deliver weather forecasts and district-level crop and livestock advisories to farmers in local languages. · [ICRISAT](directory/builders/README.md#icrisat), [India Meteorological Department](directory/builders/README.md#india-meteorological-department) · `proprietary` · [Origin](https://www.icrisat.org/) · [Details](directory/details/meghdoot.md)

[↑ Back to contents](#contents)

### Maps & Mobility

_Navigation, mapping, ride-hailing, and public transit tracking software._ · [Category page](directory/categories/maps-mobility.md)

- **[Chalo](https://chalo.com/)** — Live city bus tracking, crowd indicator, mobile bus tickets/passes, and smart card transit app across Indian cities. · [Chalo Mobility Private Limited](directory/builders/README.md#chalo-mobility-private-limited) · [Origin](https://chalo.com/) · [Details](directory/details/chalo.md)
- **[IRCTC Rail Connect](https://www.irctc.co.in/)** — Official Indian Railways reserved train ticket booking, PNR enquiry, and passenger management portal and mobile app. · [Centre for Railway Information Systems (CRIS)](directory/builders/README.md#centre-for-railway-information-systems-cris) · [Origin](https://www.irctc.co.in/) · [Details](directory/details/irctc-rail-connect.md)
- **[Mappls](https://www.mapmyindia.com/)** — Indigenous digital mapping, turn-by-turn navigation, 6-character eLoc addressing, and geospatial API/SDK platform. · [C.E. Info Systems Ltd. (MapmyIndia / Mappls)](directory/builders/README.md#ce-info-systems-ltd-mapmyindia--mappls) · [Origin](https://www.mapmyindia.com/) · [Details](directory/details/mappls.md)
- **[Namma Yatri](https://nammayatri.in/)** — Book auto-rickshaws, cabs, and metro transit with zero platform commission on an open-source mobility stack. · [Namma Yatri](directory/builders/README.md#namma-yatri) · `open-source` · [Origin](https://nammayatri.in/) · [Details](directory/details/namma-yatri.md)
- **[RailOne](https://superappsurvey.indianrailways.gov.in/)** — All-in-one Indian Railways passenger app consolidating unreserved UTS tickets, reserved ticketing, live train tracking, and Rail Madad. · [Centre for Railway Information Systems (CRIS)](directory/builders/README.md#centre-for-railway-information-systems-cris) · [Origin](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2141228) · [Details](directory/details/railone.md)
- **[Where is My Train](https://whereismytrain.in/)** — Track live Indian Railways train running status, coach positions, and offline timetables. · [Sigmoid Labs](directory/builders/README.md#sigmoid-labs) · `proprietary` · [Origin](https://whereismytrain.in/) · [Details](directory/details/where-is-my-train.md)

[↑ Back to contents](#contents)

### Commerce

_Open-network commerce apps, merchant storefronts, and inventory tools._ · [Category page](directory/categories/commerce.md)

- **[Dukaan](https://mydukaan.io/about)** — Online store builder and e-commerce platform with themes, UPI/COD checkout, delivery integrations, and inventory tools. · [Dukaan](directory/builders/README.md#dukaan) · `proprietary` · [Origin](https://mydukaan.io/about) · [Details](directory/details/dukaan.md)
- **[Khatabook](https://khatabook.com/)** — Record credit, debit, and customer ledger entries for small shops and merchants. · [Khatabook](directory/builders/README.md#khatabook) · `proprietary` · [Origin](https://khatabook.com/) · [Details](directory/details/khatabook.md)
- **[Meesho](https://www.meesho.com/)** — Online shopping marketplace and seller platform connecting Indian consumers and small merchants across fashion, home, and electronics. · [Meesho](directory/builders/README.md#meesho) · [Origin](https://en.wikipedia.org/wiki/Meesho) · [Details](directory/details/meesho.md)
- **[ONDC Reference Implementations](https://github.com/ONDC-Official/reference-implementations)** — Open-source buyer/seller protocol layer, server-side clients, and frontend UI reference apps for the ONDC network. · [Open Network for Digital Commerce](directory/builders/README.md#open-network-for-digital-commerce) · `open-source` · [Origin](https://www.ondc.org/pages/about-us.html) · [Details](directory/details/ondc-reference-implementations.md)
- **[Shiprocket](https://www.shiprocket.in/ai-instructions/)** — E-commerce shipping aggregation, fulfillment, checkout, and ONDC seller enablement platform for Indian merchants. · [Shiprocket](directory/builders/README.md#shiprocket) · `proprietary` · [Origin](https://www.shiprocket.in/ai-instructions/) · [Details](directory/details/shiprocket.md)
- **[Zoho Commerce](https://www.zoho.com/commerce/)** — No-code e-commerce store builder with catalog management, inventory, shipping, payment gateway, and marketing integrations. · [Zoho](directory/builders/README.md#zoho) · `proprietary` · [Origin](https://en.wikipedia.org/wiki/Zoho_Corporation) · [Details](directory/details/zoho-commerce.md)

[↑ Back to contents](#contents)

### Media & Creative

_Audio, publishing, typography, video, and content creation platforms._ · [Category page](directory/categories/media-creative.md)

- **[Anek](https://fonts.google.com/specimen/Anek+Devanagari)** — Open-source variable multi-script type family supporting nine Indian scripts and Latin across weight and width axes. · [Ek Type](directory/builders/README.md#ek-type) · `open-source` · [Origin](https://fonts.google.com/specimen/Anek+Devanagari) · [Details](directory/details/anek.md)
- **[Kuku FM](https://kukufm.com/)** — Listen to audiobooks, book summaries, and audio series in Indian regional languages. · [Kuku FM](directory/builders/README.md#kuku-fm) · `proprietary` · [Origin](https://kukufm.com/) · [Details](directory/details/kuku-fm.md)
- **[Memoria](https://www.memorias.in/)** — Private social memory app using invite-only Circles and events for photos, voice notes, and AI search across English, Hindi, Marathi, and Hinglish. · [Quantaracore Technologies](directory/builders/README.md#quantaracore-technologies) · `proprietary` · [Origin](https://www.memorias.in/about) · [Details](directory/details/memoria.md)
- **[Mukta](https://github.com/EkType/Mukta)** — Open-source, Unicode-compliant mono-linear font family supporting Devanagari, Gujarati, Gurmukhi, Tamil, and Latin scripts. · [Ek Type](directory/builders/README.md#ek-type) · `open-source` · [Origin](https://github.com/EkType/Mukta) · [Details](directory/details/mukta.md)
- **[Pocket FM](https://pocketfm.com/about-us)** — Audio series and fiction platform offering serialized audio dramas and audiobooks across multiple languages. · [Pocket FM](directory/builders/README.md#pocket-fm) · [Origin](https://pocketfm.com/contact-us) · [Details](directory/details/pocket-fm.md)
- **[Pratilipi](https://www.pratilipi.com/)** — Digital storytelling and self-publishing platform for stories, poems, novels, comics, and audio series across 12 Indian languages. · [Pratilipi](directory/builders/README.md#pratilipi) · `proprietary` · [Origin](https://en.wikipedia.org/wiki/Pratilipi) · [Details](directory/details/pratilipi.md)
- **[ShareChat](https://sharechat.com/)** — Multilingual social media and content-sharing platform supporting 15 Indian languages. · [Mohalla Tech](directory/builders/README.md#mohalla-tech) · [Origin](https://sharechat.com/about) · [Details](directory/details/sharechat.md)
- **[WAVES](https://prasarbharati.gov.in/en/waves/)** — Public-service OTT platform by Prasar Bharati offering live TV, Akashvani radio, video-on-demand, e-books, e-magazines, and creator content. · [Prasar Bharati](directory/builders/README.md#prasar-bharati) · [Origin](https://prasarbharati.gov.in/en/waves/) · [Details](directory/details/prasar-bharati-waves.md)

[↑ Back to contents](#contents)

### Games

_Video games and interactive entertainment built by Indian studios and makers._ · [Category page](directory/categories/games.md)

- **[Asura: Vengeance Edition](https://store.steampowered.com/app/524640/Asura_Vengeance_Edition/)** — Top-down hack-and-slash action roguelike inspired by Indian mythology featuring a procedural skill tree. · [Ogre Head Studio](directory/builders/README.md#ogre-head-studio) · [Origin](https://store.steampowered.com/app/524640/Asura_Vengeance_Edition/) · [Details](directory/details/asura-vengeance-edition.md)
- **[Indus Battle Royale](https://www.indusgame.com/)** — Indo-futuristic battle royale game set on the floating island of Virlok on planet Indus. · [SuperGaming](directory/builders/README.md#supergaming) · [Origin](https://www.supergaming.com/) · [Details](directory/details/indus-battle-royale.md)
- **[KAMLA](https://store.steampowered.com/app/2585270/KAMLA/)** — First-person survival horror game set in 1980s India where a Tantrik priest performs an exorcism ritual. · [Mad-Mantra Games](directory/builders/README.md#mad-mantra-games) · [Origin](https://store.steampowered.com/app/2585270/KAMLA/) · [Details](directory/details/kamla.md)
- **[Ludo King](https://gametion.com/)** — Digital multiplayer board game adaptation of Ludo for mobile and web. · [Gametion Technologies](directory/builders/README.md#gametion-technologies) · [Origin](https://en.wikipedia.org/wiki/Vikash_Jaiswal) · [Details](directory/details/ludo-king.md)
- **[Raji: An Ancient Epic](https://www.noddingheadsgames.com/)** — Play an action-adventure game set in ancient India with Pahari miniature art and mythology. · [Nodding Heads Games](directory/builders/README.md#nodding-heads-games) · `proprietary` · [Origin](https://www.noddingheadsgames.com/) · [Details](directory/details/raji-an-ancient-epic.md)
- **[Raji: Kaliyuga](https://store.steampowered.com/app/4096880/Raji_Kaliyuga/)** — Play the sequel to Raji: An Ancient Epic, continuing the story of Raji and Darsh in an action-adventure setting. · [Nodding Heads Games](directory/builders/README.md#nodding-heads-games) · `proprietary` · [Origin](https://www.rajithegame.com/) · [Details](directory/details/raji-kaliyuga.md)
- **[Son of Thanjai](https://sonofthanjai.game/)** — Play a cinematic action-adventure game set in 11th-century Chola-era South India featuring Surul Vaal combat. · [Ayelet Studio](directory/builders/README.md#ayelet-studio) · `proprietary` · [Origin](https://ayelet.studio/) · [Details](directory/details/son-of-thanjai.md)
- **[Unleash the Avatar](https://unleashtheavatargame.com/)** — Play a myth-inspired soulslike action RPG set in an alternate-history ancient India. · [Aeos Games](directory/builders/README.md#aeos-games) · `proprietary` · [Origin](https://unleashtheavatargame.com/) · [Details](directory/details/unleash-the-avatar.md)

[↑ Back to contents](#contents)

### Science & Engineering

_Scientific computing, CAD, simulation, and academic research software._ · [Category page](directory/categories/science-engineering.md)

- **[Bhoonidhi](https://bhoonidhi.nrsc.gov.in/)** — ISRO's Earth observation data hub and API for browsing, visualizing, and ordering remote sensing data from 47 satellites. · [National Remote Sensing Centre (ISRO)](directory/builders/README.md#national-remote-sensing-centre-isro) · `proprietary` · [Origin](https://bhoonidhi.nrsc.gov.in/) · [Details](directory/details/bhoonidhi.md)
- **[Bhuvan](https://bhuvan.nrsc.gov.in/)** — ISRO's national geospatial platform providing satellite imagery, 2D/3D terrain visualization, and thematic disaster and governance services. · [National Remote Sensing Centre (ISRO)](directory/builders/README.md#national-remote-sensing-centre-isro) · [Origin](https://bhuvan.nrsc.gov.in/) · [Details](directory/details/isro-bhuvan.md)
- **[eSim](https://esim.fossee.in/)** — Design schematics, run SPICE/HDL circuit simulations, and lay out PCBs with an open-source EDA suite. · [FOSSEE, IIT Bombay](directory/builders/README.md#fossee-iit-bombay) · `open-source` · [Origin](https://esim.fossee.in/) · [Details](directory/details/esim.md)
- **[FOSSEE Optimization Toolbox](https://github.com/FOSSEE/FOSSEE-Optimization-toolbox)** — Open-source optimization toolbox for Scilab interfacing CLP, CBC, IPOPT, and BONMIN solvers. · [FOSSEE, IIT Bombay](directory/builders/README.md#fossee-iit-bombay) · `open-source` · [Origin](https://github.com/FOSSEE/FOSSEE-Optimization-toolbox) · [Details](directory/details/fossee-optimization-toolbox.md)
- **[MOSDAC](https://mosdac.gov.in/)** — Satellite meteorological and oceanographic data archival, weather forecasting, and nowcasting portal developed by SAC/ISRO. · [Space Applications Centre (ISRO)](directory/builders/README.md#space-applications-centre-isro) · [Origin](https://mosdac.gov.in/) · [Details](directory/details/mosdac.md)
- **[Osdag](https://osdag.fossee.in/resources/developer-tools)** — Cross-platform desktop software for designing and detailing steel structures according to Indian Standard IS 800:2007. · [FOSSEE, IIT Bombay](directory/builders/README.md#fossee-iit-bombay) · `open-source` · [Origin](https://osdag.fossee.in/resources/developer-tools) · [Details](directory/details/osdag.md)
- **[PySPH](https://pysph.readthedocs.io/en/main/overview.html)** — Python-based open-source framework for Smoothed Particle Hydrodynamics (SPH) simulations that generates Cython and OpenCL code for multi-core CPU, GPU, and MPI execution. · [PySPH Developers (IIT Bombay)](directory/builders/README.md#pysph-developers-iit-bombay) · `open-source` · [Origin](https://pysph.readthedocs.io/en/main/overview.html) · [Details](directory/details/pysph.md)
- **[VEDAS](https://vedas.sac.gov.in/)** — Web-based Earth observation analytics portal and geospatial tool suite for agriculture, hydrology, air quality, and energy mapping. · [Space Applications Centre (ISRO)](directory/builders/README.md#space-applications-centre-isro) · [Origin](https://vedas.sac.gov.in/) · [Details](directory/details/vedas.md)
- **[Xcos on Cloud](https://github.com/FOSSEE/xcos_on_cloud)** — Browser-based graphical block diagram simulator bringing Scilab's Xcos simulation environment to the web. · [FOSSEE, IIT Bombay](directory/builders/README.md#fossee-iit-bombay) · `open-source` · [Origin](https://github.com/FOSSEE/xcos_on_cloud) · [Details](directory/details/xcos-on-cloud.md)

[↑ Back to contents](#contents)

### Utilities

_Document scanners, file converters, desktop helpers, and general system tools._ · [Category page](directory/categories/utilities.md)

- **[Bobble AI Keyboard](https://www.bobble.ai/)** — Multilingual AI keyboard supporting 22 official Indian languages with transliteration, swipe typing, voice input, and stickers. · [Bobble AI](directory/builders/README.md#bobble-ai) · [Origin](https://indiaai.gov.in/startup/bobble-ai) · [Details](directory/details/bobble-ai-keyboard.md)
- **[DigiBoxx](https://digiboxx.com/)** — Indian cloud file storage, sharing, and document management platform with Indian data residency and AES-256 encryption. · [Digiboxx Technologies](directory/builders/README.md#digiboxx-technologies) · `proprietary` · [Origin](https://www.thesaasnews.com/news/digiboxx-raises-an-undisclosed-amount-in-pre-series-a/) · [Details](directory/details/digiboxx.md)
- **[Indic Keyboard](https://github.com/smc/Indic-Keyboard)** — Open-source Android keyboard supporting 23 languages and 60 layouts for typing Indian scripts and transliteration. · [Swathanthra Malayalam Computing](directory/builders/README.md#swathanthra-malayalam-computing) · `open-source` · [Origin](https://gitlab.com/fdroid/fdroiddata/tree/master/metadata/org.smc.inputmethod.indic.yml) · [Details](directory/details/indic-keyboard.md)
- **[Kaagaz](https://kaagaz.app/)** — Scan documents, convert images to PDF, and organize files offline on mobile devices. · [Ordenado Labs](directory/builders/README.md#ordenado-labs) · `proprietary` · [Origin](https://kaagaz.app/) · [Details](directory/details/kaagaz.md)
- **[listmonk](https://listmonk.app/)** — Self-hosted single-binary newsletter, mailing list, and transactional email manager backed by PostgreSQL. · [Kailash Nadh](directory/builders/README.md#kailash-nadh) · `open-source` · [Origin](https://github.com/knadh) · [Details](directory/details/listmonk.md)

[↑ Back to contents](#contents)

---

## Curated Collections

- **[Open-Source Software](collections/open-source.md)** (49) — Software with a verified open-source code license.
- **[Open-Weight AI Models](collections/open-weights.md)** (8) — AI models with publicly downloadable weights.
- **[Indian-Language Tools](collections/indian-languages.md)** (52) — Software with documented support for one or more Indian languages.
- **[Self-Hostable Software](collections/self-hostable.md)** (13) — Software documented as deployable on user-controlled infrastructure.
- **[Public-Interest Technology](collections/public-interest.md)** (42) — Public services, education, health, agriculture, or public-institution software.
- **[Independent Projects](collections/independent.md)** (5) — Software created by independent makers.
- **[Historical Milestones](collections/historical-milestones.md)** (25) — Discontinued software or releases documented from 2015 or earlier.

## Historical Archive

Discontinued or retired software is preserved separately with retirement citations in the [Historical Archive](directory/archive/README.md) (`7` entries).

## Open Data & Exports

All public records are exported deterministically in machine-readable formats ([Data Dictionary](docs/data-dictionary.md)):

- [`dist/index.json`](dist/index.json) — Complete validated export with taxonomy, builders, software, and sources
- [`dist/software.csv`](dist/software.csv) — Flat software table
- [`dist/builders.csv`](dist/builders.csv) — Flat builders table
- [`dist/sources.csv`](dist/sources.csv) — Normalized citation table

## Contributing

Know software built in India that we missed, or spotted an attribution error?

- **No-code submission:** [Suggest Software](https://github.com/harvatechs/indic-software-index/issues/new?template=suggest.yml) · [Request a Correction](https://github.com/harvatechs/indic-software-index/issues/new?template=correct.yml)
- **Pull requests:** Read the [Contributing Guide](CONTRIBUTING.md) and [Research Skill](docs/research-skill.md), edit `data/`, and run `python -m scripts.validate`, `python -m scripts.build`, and `python -m scripts.check`.

## License

Released under the [MIT License](LICENSE). Third-party software, trademarks, source texts, and AI model weights referenced in this directory remain the property of their respective owners.
