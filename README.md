<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Haider Imran, Junior Data Scientist and Engineer. Heatmap of monthly average PM2.5 in Islamabad from 2019 to 2026, worst in winter.">
</picture>

I'm a BS Data Science student at Air University. I build data pipelines that check their own work, then analyse and forecast from the results. I also build the software that puts the results in front of people. The heatmap above comes from [one of my pipelines](https://github.com/haiderimran019/islamabad-pm25-analysis).

**I'm looking for data science, data analyst and data engineering internships and junior roles**, remote or in Islamabad.

[Portfolio and CV](https://haiderimran-portfolio.vercel.app) · [LinkedIn](https://www.linkedin.com/in/haider-imran-558010423/)

## Data projects

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/results-dark.svg">
  <img src="assets/results-light.svg" width="100%" alt="Cash on delivery orders are returned 25.8% of the time against 10.1% for prepaid. The selected sales forecast has 18.8% error against 23.6% for seasonal naive and 35.2% for a linear trend.">
</picture>

### [Sales warehouse and forecasting dashboard](https://github.com/haiderimran019/Sales-Data-Dashboard)
Monthly files are checked, loaded exactly once and modelled into a star schema with dbt. Bad rows are quarantined with reasons, and CI proves an incremental build matches a full rebuild. It caught a double-counted order line and 32 product ids shared by two products, in a file that looked clean. The [live dashboard](https://haiderimran019.github.io/Sales-Data-Dashboard/) forecasts from it and reports its own error. [Models and lineage](https://haiderimran019.github.io/Sales-Data-Dashboard/warehouse/).<br>
`dbt` `DuckDB` `Dagster` `SQL` `Python` `TypeScript`

### [Islamabad air quality pipeline and forecast](https://github.com/haiderimran019/islamabad-pm25-analysis)
A pipeline that joins 49,856 hourly PM2.5 readings with airport weather and archived weather forecasts in a tested SQL warehouse. Each forecast sees only what was known the evening before. Error is 17% lower than assuming tomorrow will be like today (95% interval 12% to 23%), measured over 622 days. [Dashboard](https://haiderimran019.github.io/islamabad-pm25-analysis/).<br>
`Python` `DuckDB` `SQL` `scikit-learn` `GitHub Actions`

### [Why cash-on-delivery orders fail in Pakistan](https://github.com/haiderimran019/cod-failures-pakistan)
I cleaned 584,524 rows into 408,782 orders with SQL. Cash on delivery comes back 2.55 times as often as prepaid, but only 1.71 times once category, price and season are held equal. A checkout-time risk model reaches an AUC of 0.64: good enough to choose who gets a phone call, not to refuse an order. [Dashboard](https://haiderimran019.github.io/cod-failures-pakistan/).<br>
`SQL` `SQLite` `Python` `scikit-learn` `Excel`

### [Computational study of the Qur'an's language](https://github.com/haiderimran019/quran-computational-research)
A tested, reproducible dataset of 77,881 words. I wrote my predictions down before running the final tests: three were confirmed and one was reversed.<br>
`Python` `pandas` `statsmodels`

### [Inside GPT-2: how it picks the right name](https://github.com/haiderimran019/Gpt2-ioi-Mechinterp)
A replication study that switches off parts of GPT-2 Small to see which ones it relies on. Patching a single attention head removed 37.9% of the effect. A second implementation gave the same scores to within 0.0005, and showed that attention heads and MLP layers often overlap. [Read the paper](https://github.com/haiderimran019/Gpt2-ioi-Mechinterp/blob/main/output/pdf/gpt2_ioi_research_paper.pdf).<br>
`Python` `PyTorch` `TransformerLens`

## Engineering projects

| Project | What it does | Built with |
| :--- | :--- | :--- |
| **[CityLab lab report explainer](https://github.com/haiderimran019/citylab-lab-explainer)** | Python rules classify every lab result, and AI only writes the explanation. 256 automated tests. Built solo, 3rd of 30 at Tech Fusion '26. [Live app](https://citylab-lab-explainer.vercel.app/) | Python, FastAPI, React |
| **[Documenso MCP server](https://github.com/haiderimran019/documenso-mcp)** | Lets AI assistants prepare, send and download e-signature documents. Unofficial, [published on npm](https://www.npmjs.com/package/@haiderimran019/documenso-mcp). | TypeScript, Node.js |
| **[Hisaab](https://github.com/haiderimran019/Hisaab)** | Private bookkeeping for Pakistani freelancers, with encrypted records. Limited pilot. [Live app](https://haiderimran019.github.io/Hisaab/) | TypeScript, Supabase |
| **[ER Command](https://github.com/hafeee44-lab/aicon26-er-dashboard)** | Emergency-room dashboard, a team project at AICON '26. I worked on the frontend. [Demo](https://aicon26-er-dashboard-taupe.vercel.app/) | Next.js, React |

## Skills

| | |
| :--- | :--- |
| **Data engineering** | SQL, dbt, DuckDB, Dagster, star schemas, idempotent and incremental loads, data tests, API ingestion |
| **Analysis** | Python, pandas, NumPy, SQL, Excel, hypothesis testing, time series |
| **Machine learning** | scikit-learn, regression, forecasting, backtesting, PyTorch |
| **Visualisation and apps** | Matplotlib, React dashboards, FastAPI |
| **Also** | TypeScript, C++, Git, CI/CD with GitHub Actions |

## Experience

- **Front-End AI Engineering Intern, FlyRank AI**, 2026. Remote, completed.
- **BS Data Science, Air University**, in progress.
- **Hackathons:** 3rd of 30 at Tech Fusion '26 (solo), 10th of 70 teams at NaSCon '26 (mobile frontend), and AICON '26 at NUST.
- **Open source:** pull requests awaiting review at [Supabase](https://github.com/supabase/supabase/pulls?q=is%3Apr+author%3Ahaiderimran019), [LiteLLM](https://github.com/BerriAI/litellm/pull/49615) and [Clicky](https://github.com/farzaa/clicky/pull/152).
