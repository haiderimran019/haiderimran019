<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" width="100%" alt="Haider Imran, Junior Data Scientist and Engineer. Heatmap of monthly average PM2.5 in Islamabad from 2019 to 2026, worst in winter.">
</picture>

I'm a BS Data Science student at Air University, Islamabad. I collect messy data, clean it, analyse it and forecast from it. I also build the software that puts the results in front of people. The heatmap above comes from [one of my pipelines](https://github.com/haiderimran019/islamabad-pm25-analysis).

**I'm looking for data science, data analyst and data engineering internships and junior roles**, remote or in Islamabad.

[Portfolio and CV](https://haiderimran-portfolio.vercel.app) · [LinkedIn](https://www.linkedin.com/in/haider-imran-558010423/)

## Data projects

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/results-dark.svg">
  <img src="assets/results-light.svg" width="100%" alt="Cash on delivery orders are returned 25.8% of the time against 10.1% for prepaid. The selected sales forecast has 18.8% error against 23.6% for seasonal naive and 35.2% for a linear trend.">
</picture>

### [Why cash-on-delivery orders fail in Pakistan](https://github.com/haiderimran019/cod-failures-pakistan)
I cleaned 584,524 rows into 408,782 orders with SQL and estimated what returns cost. The "cancelled" status turned out to mean different things for prepaid and COD orders, so I measured returns after dispatch instead. A customer whose first COD order came back returned the second 43.5% of the time, against 21.3% when the first was delivered.<br>
`SQL` `SQLite` `Excel` `Python`

### [Islamabad air quality pipeline and forecast](https://github.com/haiderimran019/islamabad-pm25-analysis)
A pipeline that downloads, cleans and merges 49,856 hourly readings from the OpenAQ API. 97% of days were above the WHO daily guideline. My next-day forecast beats "tomorrow will be like today" by only about 6%. The [report](https://github.com/haiderimran019/islamabad-pm25-analysis/blob/HEAD/reports/Islamabad_PM25_Report.pdf) covers what it misses.<br>
`Python` `pandas` `scikit-learn` `Matplotlib`

### [Sales dashboard that reports its own forecast error](https://github.com/haiderimran019/Sales-Data-Dashboard)
I compared 75 forecast models and scored the winner on a year it had never seen. The revenue forecast is usable. The profit forecast isn't, and the [live dashboard](https://haiderimran019.github.io/Sales-Data-Dashboard/) says so in red.<br>
`Python` `pandas` `TypeScript` `React`

### [Computational study of the Qur'an's language](https://github.com/haiderimran019/quran-computational-research)
A tested, reproducible dataset of 77,881 words. I wrote my predictions down before running the final tests: three were confirmed and one was reversed.<br>
`Python` `pandas` `statsmodels`

### [Inside GPT-2: how it picks the right name](https://github.com/haiderimran019/Gpt2-ioi-Mechinterp)
A replication study that switches off parts of GPT-2 Small to see which ones it relies on. Patching a single attention head removed 37.9% of the effect. [Read the paper](https://github.com/haiderimran019/Gpt2-ioi-Mechinterp/blob/main/output/pdf/gpt2_ioi_research_paper.pdf).<br>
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
| **Data engineering** | API ingestion, ETL, cleaning, deduplication, validation, reproducible builds |
| **Analysis** | Python, pandas, NumPy, SQL, Excel, hypothesis testing, time series |
| **Machine learning** | scikit-learn, regression, forecasting, backtesting, PyTorch |
| **Visualisation and apps** | Matplotlib, React dashboards, FastAPI |
| **Also** | TypeScript, C++, Git, GitHub Actions |

## Experience

- **Front-End AI Engineering Intern, FlyRank AI**, 2026. Remote, completed.
- **BS Data Science, Air University**, in progress.
- **Hackathons:** 3rd of 30 at Tech Fusion '26 (solo), 10th of 70 teams at NaSCon '26 (mobile frontend), and AICON '26 at NUST.
- **Open source:** pull requests awaiting review at [Supabase](https://github.com/supabase/supabase/pulls?q=is%3Apr+author%3Ahaiderimran019), [LiteLLM](https://github.com/BerriAI/litellm/pull/49615) and [Clicky](https://github.com/farzaa/clicky/pull/152).
