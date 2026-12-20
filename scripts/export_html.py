"""Create a portable reading copy from the executed notebook, including its code."""

import re
from pathlib import Path

import nbformat
from bs4 import BeautifulSoup
from nbconvert import HTMLExporter

ROOT = Path(__file__).resolve().parents[1]
STEM = "student_performance_ml"

# Keep descriptions in notebook order and validate figure names before pairing.
DESCRIPTIONS = {
    "missingness": "Missing rates and a 500-row sample of gaps. All fields except the identifier have about 5% missing.",
    "numeric_distributions": "Raw numeric histograms and box plots expose negative hours, impossible attendance and very high grades.",
    "categorical_balance": "Counts by participation, parent education and pass status. Passes and failures are nearly balanced.",
    "corr_heatmap": "The raw numeric features and pass label have near-zero pairwise correlations.",
    "before_after_remediation": "Training distributions before and after domain cleaning and percentile clipping.",
    "kmeans_elbow": "Within-cluster inertia decreases as the number of clusters increases from two to eight.",
    "confusion_matrices": "Four classifiers on held-out students. The majority classifier overlooks every failing student.",
    "roc_curves": "ROC curves for all four classifiers against a diagonal reference.",
    "regression_residuals": "Grade residuals against predicted marks and a histogram of the errors.",
    "clustering_metrics": "Silhouette and Davies–Bouldin by cluster count. The low silhouettes indicate overlap.",
    "validation_learning_curves": "Training and validation accuracy by tree depth, neighbour count and training sample size.",
    "bias_variance": "Estimated squared bias and variance at five depths under the empirical training distribution.",
    "feature_transforms": "Raw grades, log transform, Yeo–Johnson transformation and quantile bins.",
    "constructed_features": "Distributions of engagement, grade per hour, education rank and high attendance.",
    "pca_scree": "Individual and cumulative explained variance with a reference line at 90 percent.",
    "svd_reconstruction": "Singular values and relative reconstruction error by retained rank.",
    "pca_vs_lda": "Two-dimensional PCA and LDA coordinates coloured by true grade band.",
    "feature_redundancy": "Feature correlations. The first and second grading periods are strongly correlated.",
    "cv_vs_k": "Validation accuracy by number of selected features against the majority baseline.",
    "discrete_distributions": "Simulated passes among ten students and fitted discrete models for missing fields per record.",
    "continuous_normality": "Normal densities and quantile plots for hours, attendance and grades. Raw grades have a heavy upper tail.",
    "multivariate_pairs": "Pairwise scatter plots and marginal distributions of cleaned measurements by pass status.",
    "clt": "Histograms and normal quantile plots of 2,000 sample means at sizes 5, 30 and 100.",
    "multiclass_cm": "Confusion matrices for categorical Naive Bayes and one-vs-rest logistic regression across three grade bands.",
    "bn_dag": "Proposed graph linking study time, prior failures, earlier grades and passing.",
    "final_pipeline_comparison": "Five-fold accuracy and ROC-AUC of the dummy, untuned tree, tuned pipeline and PCA with Gaussian Naive Bayes.",
}

STYLE = """
body.jp-Notebook {font-family:system-ui,sans-serif; margin:auto; max-width:1110px; padding: 1.8rem 4% 5rem; background:white;
 --jp-content-font-size1:16px; --jp-content-line-height:1.6; --jp-content-font-color1:#20344a;}
.jp-Notebook h1 {color:#143854; font-weight:750; letter-spacing:-.035em; line-height:1.12}
.jp-Notebook h2 {border-top:3px solid #10746d; padding-top:1.1rem; color:#123851; font-weight:650}
.jp-Notebook .jp-Cell {padding:4px 0}
.jp-Notebook .jp-Cell-inputWrapper .jp-InputPrompt, .jp-Notebook .jp-OutputPrompt {display:none}
.jp-Notebook .jp-OutputArea-output {padding: .4rem 0; overflow-x:auto}
.jp-Notebook .jp-RenderedHTMLCommon table {margin:0 auto 1em 0; font-size:14px}
.jp-Notebook table thead tr {background:#163950;color:white}
.jp-Notebook .jp-RenderedHTMLCommon th, .jp-Notebook .jp-RenderedHTMLCommon td {padding:7px 10px}
.jp-Notebook .jp-RenderedImage img {max-width:100%; height:auto}
.jp-Notebook summary {cursor:pointer;color:#13665f;font-size:14px;padding:.35em 0}
.jp-Notebook nav {display:grid;grid-template-columns:1fr 1fr;gap:.5rem 1.1rem;background:#edf6f5;
 padding:1.35rem;margin:1rem 0;border-radius:.3rem}
.jp-Notebook nav a {color:#16495a;text-decoration:none;line-height:1.55;font-size:15px}
.jp-Notebook nav a:hover {text-decoration:underline}
.jp-Notebook aside {border-left:4px solid #167973; padding:.75rem 1.1rem; line-height:1.6; color:#163950; background:#f6f8fb}
.jp-Notebook aside a {color:#10655e}
.jp-Notebook nav b {font-size:14px;letter-spacing:.06em;color:#10655e}
.jp-Notebook a.anchor-link {display:none}
@media(max-width:680px){.jp-Notebook nav{display:block}.jp-Notebook nav>*{display:block;margin:.5em 0}}
@media print{details, nav {display:none!important} img,table{break-inside:avoid}}
"""


def main():
    book = nbformat.read(ROOT / "notebooks" / (STEM + ".ipynb"), as_version=4)
    exporter = HTMLExporter(template_name="lab")
    html, _ = exporter.from_notebook_node(book)
    doc = BeautifulSoup(html, "html.parser")
    doc.title.string = "CS405PC · Student performance · Units I and II"
    for node in doc.select("script, link[rel=stylesheet]"):
        node.decompose()
    style = doc.new_tag("style")
    style.string = STYLE
    doc.head.append(style)
    names = re.findall(r'save_fig\([^,]+,\s*"fig_\d+_([^"]+)"', "\n".join(c.source for c in book.cells))
    for image, name in zip(doc.select("img"), names, strict=True):
        image["alt"] = DESCRIPTIONS[name]
    for i, (cell, node) in enumerate(zip(book.cells, doc.select(".jp-Cell"), strict=True)):
        node["id"] = f"cell-{i}"
        if cell.cell_type != "code":
            continue
        panel = doc.new_tag("details")
        node.select_one(".jp-Cell-inputWrapper").wrap(panel)
        label = doc.new_tag("summary")
        label.string = f"Python · cell {i}"
        panel.insert(0, label)
    nav = doc.new_tag("nav", attrs={"aria-label": "Course sections"})
    headings = doc.select("h2")[1:]
    if len(headings) != 12:
        raise ValueError("Expected twelve numbered sections")
    for unit in [1, 2]:
        item = doc.new_tag("b")
        item.string = "UNIT I · MODEL PREPARATION" if unit == 1 else "UNIT II · FEATURES AND PROBABILITY"
        nav.append(item)
    for idx in range(6):
        for j in [idx, idx + 6]:
            heading = headings[j]
            heading["id"] = f"section-{j + 1}"
            anchor = heading.select_one("a.anchor-link")
            if anchor:
                anchor.decompose()
            link = doc.new_tag("a", href=f"#section-{j + 1}")
            link.string = heading.get_text(strip=True)
            nav.append(link)
    doc.select_one("#cell-1").insert_after(nav)
    means = doc.select_one("#cell-70 tbody tr:last-child")
    if means:
        full, reduced, dummy = [float(x.get_text(strip=True)) for x in means.select("td")]
        finding = doc.new_tag("aside")
        finding.string = (
            f"Across five folds, logistic regression averaged {full:.2%} accuracy with earlier grades "
            f"and {reduced:.2%} without them. The majority baseline averaged {dummy:.2%}. "
        )
        link = doc.new_tag("a", href="#cell-70")
        link.string = "Compare the five folds"
        finding.append(link)
        nav.insert_before(finding)
    (ROOT / "reports").mkdir(exist_ok=True)
    report = "\n".join(line.rstrip() for line in str(doc).split("\n"))
    (ROOT / "reports" / (STEM + ".html")).write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
