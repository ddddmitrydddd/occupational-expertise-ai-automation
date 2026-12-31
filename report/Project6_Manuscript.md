# Occupational expertise, worker automation preferences, and AI tool coverage: an AI-assisted secondary analysis

Project 6 | Independent secondary analysis | 30 December 2026

## Abstract

This exploratory study examined whether workers’ perceived task expertise and expert-assessed expertise relate to automation preferences, and whether available AI tools disproportionately cover specialized tasks. Secondary analyses used 5,731 worker–task evaluations from WORKBank and task-level data from Cohere’s Automation’s Early Footprint (ATE). Within-worker models showed a negative association between worker-rated expertise and automation desire (b = −0.141, 95% CI [−0.183, −0.099]), but little evidence of an association for expert-rated expertise (b = 0.007, CI [−0.042, 0.055]). Expert-rating agreement was modest (ICC = 0.283). Within occupations, tool coverage showed no clear linear association with task specialization. The results motivate attention to measurement differences rather than a causal account of resistance to automation.

## Introduction

WORKBank investigates worker preferences and automation capability across occupations (Shao et al., 2025). Cohere’s ATE examines the distribution of AI tools across occupational tasks (Munyikwa et al., 2026). This project asks three related questions: whether expertise ratings predict automation desire and preferred human agency within workers; whether tool coverage varies with specialization within occupations; and whether covered tasks are more desired for automation. The analyses are exploratory, not preregistered.

## Data and preparation

WORKBank contained 5,731 evaluations by 1,361 observed workers across 844 tasks and 104 occupations. The worker metadata file contained 1,500 records; not all contributed evaluations. The expert file contained 2,057 rows, reduced to 2,038 after exact deduplication, spanning 846 tasks. Expert ratings were averaged by task ID and joined to worker ratings. The ATE files contained 18,796 tasks across 895 occupations and 694,411 candidate matches. A task was considered covered when at least one tool match was classified as good. Task and occupation keys linked WORKBank and ATE; O*NET 29.2 provided occupational context. A PyArrow read reproduced all archived decoded fields in the three ATE tables, including six fields for each candidate match. Numeric comparisons used relative and absolute tolerances of 1e-10.

## Statistical methods

Worker-level linear models demeaned outcomes and predictors within each worker, then fitted ordinary least squares without an intercept, with two-way clustered standard errors by worker and task. Outcomes were automation desire and human agency ratings; predictors were worker-rated expertise, mean expert-rated expertise, expert automation capacity, enjoyment, core skill and job security ratings. Coefficients represent rating-scale point differences per predictor point. The models included 175 singleton workers whose demeaned observations contribute no slope information; inference corrections warrant review. Expert agreement was assessed using a one-way single-rating intraclass correlation (ICC). For ATE, a linear probability model with occupation fixed effects and occupation-clustered errors estimated coverage change per ten specialization percentile points among occupations with both covered and uncovered tasks. A separate within-worker model compared desire for covered and uncovered software-performable tasks, with and without enjoyment and perceived expertise controls.

## Results

Expert and worker expertise ratings correlated at r = 0.166 across evaluations. Among 825 multiply rated tasks (2,017 ratings), ICC(1,1) was 0.283; approximate mean-rating reliability was 0.491. Mean pairwise absolute disagreement was 1.077 points and exact agreement was 27.5%, weighting tasks equally. Table 1 reports the adjusted within-worker estimates. Enjoyment was negatively associated with desire; descriptively, mean desire was 3.655 at enjoyment level 1 and 2.698 at level 5.

Table 1. Adjusted within-worker coefficients (5,731 evaluations).

| Predictor | Desire b [95% CI] | Agency b [95% CI] |
|---|---|---|
| Worker expertise | −.141 [−.183, −.099] | .311 [.274, .348] |
| Expert expertise | .007 [−.042, .055] | .001 [−.042, .044] |
| Enjoyment | −.283 [−.326, −.240] | .107 [.070, .144] |
| Capacity | .082 [.039, .126] | −.082 [−.121, −.042] |
| Core skill | −.030 [−.068, .009] | .038 [.001, .074] |
| Job security | −.054 [−.094, −.013] | .070 [.034, .106] |

## Tool coverage and preferences

Of 9,423 software-performable ATE tasks, 1,380 (14.6%) were covered. Among 6,246 tasks in 483 mixed-coverage occupations, the estimated coverage change per ten specialization percentile points was −0.062 percentage points (95% CI [−0.437, 0.314], p = .748). The equal-occupation mean specialization difference between covered and uncovered tasks was −2.423 percentile points (Wilcoxon p = .0635). The WORKBank–ATE join matched all 5,731 evaluations; 5,396 evaluations across 797 tasks were eligible. Mean desire was 3.008 for covered and 3.011 for uncovered tasks. Within-worker analysis retained 5,207 evaluations from 1,164 workers; the unadjusted coverage coefficient was 0.053 (CI [−0.024, 0.130]), and the adjusted estimate was 0.036 (CI [−0.031, 0.103]).

## Discussion

The main methodological observation is that worker-rated and expert-rated expertise behave differently in conditional models. This does not establish that perceived expertise is more important than objective expertise: neither rating is an established objective measure, and the coefficient difference was not formally tested. Shared self-report variance, differences in constructs and expert-rating noise are plausible explanations. Enjoyment and the lack of clear specialization targeting are consistent with themes already reported by WORKBank and ATE; the within-worker and within-occupation analyses provide alternative specifications rather than established novel discoveries. The rating discrepancy and agreement estimates are potential methodological extensions whose novelty has not been established.

## Limitations

The analysis is observational and exploratory. Demeaning removes stable worker differences but not task-specific confounding or shared measurement bias. Controls may be mediators or colliders. The ICC assumes exchangeable raters and lacks an uncertainty interval; a crossed-rater model was not fitted. Exact questionnaire wording and the complete original notebooks were not verified. Specialization is a linguistic task measure, not validated psychological expertise. Tool coverage is not adoption or developer intent. Null results do not demonstrate equivalence. Exploratory occupation and threshold analyses are retained in the compendium, but do not establish robust subgroup effects. The extraction check covers only the six selected match fields. It cannot validate the underlying tool classifications. No comprehensive novelty review or external peer review was conducted.

## Conclusion

Worker-rated expertise and enjoyment show conditional associations with automation preferences, whereas expert-rated expertise and tool coverage show less clear associations in the fitted models. The findings are best preserved as an exploratory secondary analysis of how the choice of expertise measure affects interpretation.

## References

Shao, Y., et al. (2025). Future of Work with AI Agents: Auditing Automation and Augmentation Potential across the U.S. Workforce. https://arxiv.org/abs/2506.06576

WORKBank data and code: https://github.com/SALT-NLP/workbank

Munyikwa, Z., et al. (2026). Automation’s Early Footprint: Where AI Agents Are (and Aren’t) Being Built. https://cohere.com/blog/automations-early-footprint

ATE dataset: https://huggingface.co/datasets/CohereLabs/ATE

U.S. Department of Labor, Employment and Training Administration. O*NET 29.2 database. https://www.onetcenter.org/db_releases.html