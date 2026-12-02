-- SQLite: import data/items.csv as items and data/education_crosstab.csv as education.
-- Agreement is not malnutrition prevalence.
SELECT theme, statement, ROUND(100.0*(strongly_agree+agree)/total,2) AS agreement_pct
FROM items ORDER BY agreement_pct DESC;
SELECT theme, COUNT(*) AS items, SUM(CASE WHEN strongly_agree+agree+disagree+strongly_disagree=total THEN 1 ELSE 0 END) AS valid_items
FROM items GROUP BY theme;
SELECT category, agree, total, ROUND(100.0*agree/total,2) AS agreement_pct FROM education;
