# Catálogos de skills, agentes y scripts

[Inventario de tecnologías y metodologías para observatorios](../../../../investigacion-observatorios/inventario-tecnologias-y-metodologias.md)


### Nimrod Fisher

31 skills listadas en el README de la biblioteca. [Catálogo original](https://github.com/nimrodfisher/data-analytics-skills#-skill-categories).

| Familia o skill | Entradas publicadas |
| --- | --- |
| Calidad y validación | `programmatic-eda`, `data-quality-audit`, `query-validation` |
| Documentación y conocimiento | `semantic-model-builder`, `analysis-documentation`, `data-catalog-entry`, `sql-to-business-logic`, `analysis-assumptions-log`, `metric-reconciliation`, `schema-mapper` |
| Análisis e investigación | `cohort-analysis`, `segmentation-analysis`, `funnel-analysis`, `time-series-analysis`, `root-cause-investigation`, `ab-test-analysis`, `business-metrics-calculator` |
| Visualización y comunicación | `insight-synthesis`, `visualization-builder`, `executive-summary-generator`, `dashboard-specification`, `data-narrative-builder` |
| Comunicación con interesados | `technical-to-business-translator`, `stakeholder-requirements-gathering`, `analysis-qa-checklist`, `methodology-explainer`, `impact-quantification` |
| Planificación y revisión | `analysis-planning`, `context-packager`, `peer-review-template`, `analysis-retrospective` |

### Borghei

8 skills, 35 scripts documentados, incluidos los módulos compartidos, y 2 agentes. [Guía original](https://github.com/borghei/Claude-Skills/blob/main/data-analytics/CLAUDE.md).

| Familia o skill | Entradas publicadas |
| --- | --- |
| [data-analyst](https://github.com/borghei/Claude-Skills/tree/main/data-analytics/data-analyst/SKILL.md) | `data_profiler.py`, `query_optimizer.py`, `report_generator.py`, `profile_core.py` |
| [statistical-analyst](https://github.com/borghei/Claude-Skills/tree/main/data-analytics/statistical-analyst/SKILL.md) | `stats_core.py`, `test_selector.py`, `run_test.py`, `test_impl.py` |
| [data-storytelling](https://github.com/borghei/Claude-Skills/tree/main/data-analytics/data-storytelling/SKILL.md) | `number_checker.py`, `finding_checker.py`, `chart_recommender.py`, `story_core.py`, `figure_index.py` |
| [survey-analyzer](https://github.com/borghei/Claude-Skills/tree/main/data-analytics/survey-analyzer/SKILL.md) | `survey_results.py`, `questionnaire_check.py`, `survey_core.py`, `survey_items.py`, `survey_segments.py` |
| [data-scientist](https://github.com/borghei/Claude-Skills/tree/main/data-analytics/data-scientist/SKILL.md) | `hypothesis_tester.py`, `model_evaluator.py`, `stats_lib.py`, `feature_selector.py`, `experiment_tracker.py` |
| [analytics-engineer](https://github.com/borghei/Claude-Skills/tree/main/data-analytics/analytics-engineer/SKILL.md) | `quality_scorer.py`, `impact_analyzer.py`, `schema_diff.py`, `doc_generator.py`, `dbt_common.py` |
| [business-intelligence](https://github.com/borghei/Claude-Skills/tree/main/data-analytics/business-intelligence/SKILL.md) | `metric_validator.py`, `kpi_tracker.py`, `dashboard_spec_generator.py`, `dashboard_reviewer.py` |
| [ml-ops-engineer](https://github.com/borghei/Claude-Skills/tree/main/data-analytics/ml-ops-engineer/SKILL.md) | `drift_detector.py`, `pipeline_validator.py`, `model_registry.py` |

**Agentes** `cs-data-analyst` y `cs-data-scientist`.

**Verificación del catálogo** `skill_contract_check.py` aparece por separado como verificador de contratos del repositorio.

### K-Dense

177 fichas identificadas por nombre en el catálogo original. La lista incluye guías metodológicas, interfaces de acceso y paquetes. [Catálogo original](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/docs/skills.md).

| Familia o skill | Entradas publicadas |
| --- | --- |
| Acceso a bases científicas | Database Lookup, DepMap, Folklore Variant Evidence, Imaging Data Commons, PrimeKG, NCATS ARAX, U.S. Treasury Fiscal Data, Ontology Term Resolution, Pathogen Variant Surveillance, Hugging Science |
| LIMS y plataformas de investigación | Benchling Integration |
| Plataformas de datos científicos | DNAnexus Integration |
| Automatización de laboratorio | Opentrons Integration, Ginkgo Cloud Lab |
| Cuadernos electrónicos de laboratorio | LabArchives Integration, Open Notebook |
| Ejecución de flujos | LatchBio Integration, Nextflow, pacsomatic |
| Microscopía y datos de imagen | OMERO Integration |
| Organización de protocolos | Protocols.io Integration |
| Bioinformática y genómica | Primer Design, MAGeCK, QIIME 2 Amplicon, AlphaGenome, AnnData, Arboreto, Biopython, BioServices, Bulk RNA-seq, Cellxgene Census, deepTools, FlowIO, FlowKit, gget, Genomic Coordinates, Genomic Intelligence, geniml, Gtars, OneKGPd, Waypoint Bio, Polars-Bio, pysam, PyDESeq2, Pathway Enrichment, Scanpy, scVelo, scvi-tools, scikit-bio, TileDB-VCF, Zarr |
| Infraestructura de datos | DataLad, LaminDB, Modal, Optimize for GPU |
| Quimioinformática | nmrglue, Datamol, DeepChem, DiffDock, MedChem, Molfeat, PyTDC, RDKit, Rowan, TorchDrug |
| Farmacología y farmacometría | PK/PD Modelling |
| Investigación preclínica | RELSA Severity Assessment |
| Espectrometría y proteómica | matchms, pyOpenMS |
| Microscopía y patología digital | CellProfiler, DeepSpot-M, histolab, PathML, pydicom |
| Investigación en datos de salud | PyHealth |
| Documentación clínica | Clinical Decision Support, Clinical Reports, Treatment Plans |
| Neurociencia | NWB Conversion, BIDS, NeuroKit2, Neuropixels-Analysis |
| Estructuras y proteínas | RELION, Adaptyv, ESM (Evolutionary Scale Modeling), Glycoengineering, Molecular Dynamics, Tamarind |
| Biología de sistemas | 13C Metabolic Flux, Tellurium |
| Aprendizaje automático y computación cuántica | aeon, Cirq, PufferLib, PyMC, PyMOO, PyTorch Lightning, PennyLane, Qiskit, QuTiP, scikit-learn, scikit-survival, SHAP, Stable Baselines3, statsmodels, TimesFM Forecasting, Torch Geometric, Transformers, UMAP-learn |
| Oceanografía química | Marine Carbonate Chemistry |
| Materiales, química y astronomía | pycalphad, Astropy, COBRApy, Pymatgen |
| Ingeniería y simulación | Cantera, PyBaMM, Lab Hardware CAD, Fictiv, MATLAB/Octave, FluidSim, OpenPIV, SimPy, SymPy |
| Análisis y visualización | Dask, GeoMaster, GeoPandas, Matplotlib, NetworkX, Polars, Seaborn, Uncertainty & Units, Vaex |
| Filogenética | ETE Toolkit, Phylogenetics |
| Frameworks de agentes | Pi Agent |
| Optimización automatizada | Arbor |
| Comunicación científica | BGPT Paper Search, pyzotero, Citation Management, Generate Image, Infographics, LaTeX Posters, Market Research Reports, PPTX Posters, Scientific Schematics, Scientific Slides, Venue Templates |
| Procesamiento documental | MarkItDown, LiteParse, Markdown & Mermaid Writing |
| Integración de equipos | PyLabRobot |
| Recursos computacionales | Autoskill, Get Available Resources |
| Investigación y formulación de proyectos | Paperclip, Paperzilla, Paper Lookup, Research Grants, Research Lookup, Scholar Evaluation |
| Normas y validación | ISO Standards Readiness, Analytical Method Validation |
| Metodología y análisis | Experimental Design, Exploratory Data Analysis, Hypothesis Generation, HypoGeniC, Literature Review, Peer Review, Scientific Brainstorming, Scientific Critical Thinking, Scientific Visualization, Scientific Writing, Statistical Analysis, Statistical Power |
| Decisiones y escenarios | Consciousness Council, DHDNA Profiler, What-If Oracle |
| Búsqueda y recuperación | Exa Search, Parallel Web |

### Referencias originales con acceso parcial

- La ficha Advanced Data Analysis publica alcance, formatos, bibliotecas y objetivos de análisis. El directorio Claude Cowork remite al catálogo de Borghei. [MCP Market](https://mcpmarket.com/tools/skills/advanced-data-analysis-1) · [Claude Cowork](https://claudecowork.im/resources/data-analytics-skills).
- De Medium se obtuvo la introducción pública. De LinkedIn Learning, el temario y los nombres de las etapas. [Medium](https://medium.com/codetodeploy/9-claude-skills-that-make-data-analysis-and-automation-surprisingly-easy-d0952295a420) · [LinkedIn Learning](https://www.linkedin.com/learning/claude-code-for-data-analysis-build-repeatable-reliable-workflows).
- La consulta directa de las fichas Interpretation Fundamentals e Implementation Fundamental no devolvió texto verificable. Para los dos videos del pedido no se verificaron subtítulos ni transcripción. [Interpretation Fundamentals](https://mcpmarket.com/tools/skills/data-mining-interpretation-fundamentals) · [Implementation Fundamental](https://www.skillsdirectory.com/skills/neuralblitz-data-mining-implementation-fundamental) · [Primer video](https://www.youtube.com/watch?v=baF7fVLEN4Q) · [Segundo video](https://www.youtube.com/watch?v=iCzl044aGMM).

---

[Mapa](../../../../MAPA.md) · doc.c63f0565bf31f1
