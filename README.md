RAG Configuration Comparison and Failure Analysis
Project Overview
This project evaluates three Retrieval-Augmented Generation (RAG) configuration variants using a golden dataset of 30 questions.

It also analyzes the eight lowest-scoring questions, identifies retrieval or generation failures, applies improvements, and compares before-and-after evaluation results.

Project Objectives
Task 1: RAG Configuration Comparison
Compare three RAG configurations:

Variant	Configuration
A	Small Chunk + Vector Search
B	Large Chunk + Hybrid Search
C	Large Chunk + Hybrid Search + Reranking
Evaluation metrics:

Faithfulness

Answer Relevancy

Context Precision

Context Recall

Average Execution Time

Estimated API Cost

Task 2: Failure Analysis and Improvement
Identify the eight lowest-scoring questions.

Classify failures as retrieval or generation failures.

Apply suitable improvements.

Compare before-and-after scores.

Calculate overall improvement.

Project Structure
RAG_Configuration_and_Failure_Analysis/
│
├── config/
│   └── variants.py
│
├── data/
│   ├── create_dataset.py
│   ├── documents.json
│   └── golden_30.jsonl
│
├── evaluation/
│   ├── metrics.py
│   ├── task1_variant_evaluation.py
│   ├── generate_chart.py
│   └── task2_failure_analysis.py
│
├── pipeline/
│   └── retriever.py
│
├── reports/
│   ├── task1_detailed_results.csv
│   ├── task1_comparison.csv
│   ├── task1_comparison_chart.svg
│   └── task2_failure_analysis.csv
│
├── main.py
├── README.md
└── requirements.txt
Technologies Used
Python

TF-IDF Vectorization

Cosine Similarity

Hybrid Retrieval

Keyword-Based Reranking

CSV and JSONL

PowerShell

Git and GitHub

Dataset
Total documents: 10

Total golden questions: 30

Configuration variants: 3

Total Task 1 evaluations: 90

Task 1 Results
Metric	Variant A	Variant B	Variant C
Faithfulness	1.0000	1.0000	1.0000
Answer Relevancy	0.8058	0.8058	0.8058
Context Precision	0.2200	0.2267	0.2267
Context Recall	0.9863	0.9780	0.9780
Average Time (seconds)	0.0068	0.0053	0.0061
Estimated API Cost (INR)	0.00	0.00	0.00
Task 1 Conclusion
Variant A achieved the highest average across the four custom evaluation metrics.

Variant B had the fastest average execution time.

Variant B and Variant C achieved the highest context precision.

Variant A achieved the highest context recall.

Task 2 Results
Eight lowest-scoring questions were analyzed.

Result	Count
Total questions analyzed	8
Retrieval failures	0
Generation failures	8
Questions improved	2
Questions unchanged	6
Before and After Comparison
Measurement	Score
Overall Before Average	0.6129
Overall After Average	0.6519
Overall Improvement	+0.0391
Questions Q12 and Q20 showed improvement after updating the answer-selection logic.

Failure Analysis Conclusion
All eight selected questions had their expected source document in the retrieved results. Therefore, they were classified as generation failures.

The answer-selection logic was improved to prioritize meaningful question keywords and select more relevant sentences.

The overall average score increased from 0.6129 to 0.6519.

No retrieval failures were observed in the selected eight questions.

How to Run the Project
Run commands from the project root directory.

1. Create the dataset
python data/create_dataset.py
2. Run Task 1
python -m evaluation.task1_variant_evaluation
3. Generate comparison chart
python -m evaluation.generate_chart
4. Run Task 2
python -m evaluation.task2_failure_analysis
Reports Generated
All evaluation outputs are saved in the reports/ directory.

task1_detailed_results.csv – Detailed results for all 90 evaluations.

task1_comparison.csv – Average comparison of three configurations.

task1_comparison_chart.svg – Visual comparison of evaluation metrics.

task2_failure_analysis.csv – Failure classification and before/after results.

Important Evaluation Note
This project uses locally implemented custom lexical evaluation metrics as lightweight proxies.

These scores are not genuine RAGAS evaluation scores and should not be interpreted as equivalent to RAGAS metrics.

The retrieval pipeline uses TF-IDF and cosine similarity. Hybrid retrieval combines vector and keyword scores. The reranking step uses a lightweight keyword-based scoring adjustment rather than a trained cross-encoder model.

No paid LLM API was used. The estimated API cost is therefore ₹0.00. Execution times represent local processing time.

Future Improvements
Integrate genuine semantic embeddings.

Implement a trained cross-encoder reranker.

Add LLM-based answer generation.

Integrate genuine RAGAS evaluation.

Expand the golden dataset.

Perform repeated statistical evaluation runs.

Final Conclusion
This project compares three RAG retrieval configurations and analyzes the eight lowest-scoring questions.

Variant