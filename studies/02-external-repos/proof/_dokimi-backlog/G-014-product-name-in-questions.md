# G-014 Question generation treats the product label as a real package (gap)

**Seen:** `eval questions generate --product optimization-zone-pyml` over the optimization-zone NumPy/scikit-learn/XGBoost pages: 14 of 16 questions were about "installing optimization-zone-pyml", a package that does not exist. With a descriptive product ("NumPy, scikit-learn and XGBoost on Intel Xeon") all 16 were sound.
**Evidence:** optimization-zone/runs/E1-questions-generate__* vs E1b-*.
**Fix:** a `--product-kind {library,doc-collection}` (or detect `local:` doc sources with several products) so the prompt does not present the label as an installable thing; and a free check after generation: warn when the product label appears verbatim in more than a quarter of the questions and is not a token of the docs.
**Test:** stub generator returning label-heavy questions; assert the warning.
