# Synthetic Survey Data Generator

## 1. Overview

The **Synthetic Survey Data Generator** is a powerful Python script designed to create **complex and realistic synthetic survey datasets**.
It uses a **multi-layered, rule-based engine** to model the intricate relationships between demographic variables and opinion-based responses.

The final output is a `data.csv` file suitable for:

* Data analysis
* Machine learning model training
* Software testing

This document serves as a comprehensive guide for setting up, executing, and modifying the script to fit your specific data requirements.

---

## 2. Getting Started

### Prerequisites

* **Python 3.x** — The script requires a Python 3 environment.
* Uses only standard libraries:

  * `csv`
  * `random`
  * `math`

### Setup

1. **Save the Script:**
   Save the provided Python code as a file, e.g.:

   ```bash
   script.py
   ```

2. **Create a Project Directory:**
   Place the script in a dedicated folder for your project.
   This folder will also contain the generated CSV file.

---

## 3. Execution and Usage

Running the script involves configuring generation parameters, executing it, and verifying the output.

### Step 1: Configure Generation Parameters

Before running the script, configure the output by editing the following block at the bottom of the file:

```python
if __name__ == "__main__":
    # Adjust these values as required
    NUMBER_OF_SAMPLES = 500
    OUTPUT_FILE = 'data.csv'

    # ... script execution logic
```

* `NUMBER_OF_SAMPLES`: Integer — determines how many survey responses (rows) are generated.
* `OUTPUT_FILE`: String — sets the name of the generated CSV file.

---

### Step 2: Run the Script

1. Open your **terminal** or **command prompt**.
2. Navigate to your project folder:

   ```bash
   cd path/to/your/project_folder
   ```
3. Run the script:

   ```bash
   python script.py
   ```

---

### Step 3: Verify the Output

Upon successful execution, you’ll see a confirmation message:

```
Generating 500 samples with comprehensive rules...
Successfully generated and saved data to data.csv
```

A new file (e.g., `data.csv`) will appear in the same directory, containing the generated data with appropriate column headers.

---

## 4. Modifying the Script

The generator is designed to be **highly extensible**.
You can modify existing questions, add new ones, and adjust the rule logic to fit your use case.

### General Guidelines

* **Create Backups:** Always save a copy before making major changes.
* **Modify Incrementally:** Change one part at a time and test frequently.
* **Respect the Structure:** Ensure new question names are consistent across:

  * `CATEGORICAL_QUESTIONS`
  * `LIKERT_QUESTIONS`
  * Rule definitions

---

### 4.1 Adding New Questions

#### Adding a Categorical Question

1. Add the new question and options to the `CATEGORICAL_QUESTIONS` dictionary:

   ```python
   'Region': ['North', 'South', 'East', 'West'],
   ```
2. (Optional) Add weighted probabilities in `WEIGHTED_DEMOGRAPHIC_DISTRIBUTIONS`.
3. (Optional) Integrate the new category into relevant rule sets.

#### Adding a Likert Scale Question

1. Add the question to the `LIKERT_QUESTIONS` list:

   ```python
   'Q17_Govt_Is_Transparent'
   ```
2. (Optional) Create rules in:

   * `CATEGORICAL_LIKERT_ASSOCIATION_RULES`
   * `INTER_LIKERT_CORRELATION_RULES`
     If no rules are defined, default distributions will be used.

---

### 4.2 Modifying Existing Questions and Rules

* **Change Options:**
  Edit the option list in `CATEGORICAL_QUESTIONS` (e.g., updating `Education` options).
  Make sure to update any rules referencing those options.

* **Adjust Weights:**
  Modify weights in `WEIGHTED_DEMOGRAPHIC_DISTRIBUTIONS`.
  These are relative, not absolute — they don’t need to sum to 100.

* **Tune Opinions:**
  Adjust `mean` and `std_dev` values in `CATEGORICAL_LIKERT_ASSOCIATION_RULES`
  to control response distributions:

  * `mean`: Center of the response distribution.
  * `std_dev`: Spread — lower values create consistent responses.

---

## 5. The Rules Engine in Detail

Understanding the **five rule sets** is key to mastering the generator.

| Rule Set                                    | Purpose                                                                | Example / Notes                                                                                                                                       |
| ------------------------------------------- | ---------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1. WEIGHTED_DEMOGRAPHIC_DISTRIBUTIONS**   | Controls overall demographic composition.                              | Defines how common each demographic group is.                                                                                                         |
| **2. CATEGORICAL_TO_CATEGORICAL_RULES**     | Establishes conditional relationships between categories.              | Example:<br>`([('Occupation', 'Business'), ('Monthly_Income', '2L and above')], 'Primary_News_Source', {'options': ['Newspapers'], 'weights': [90]})` |
| **3. CATEGORICAL_LIKERT_ASSOCIATION_RULES** | Links demographics to opinion responses using a Gaussian distribution. | `mean=4.5` → responses cluster around 4–5<br>`std_dev=1.5` → more varied responses                                                                    |
| **4. INTER_LIKERT_CORRELATION_RULES**       | Models internal consistency across opinion questions.                  | Runs twice to allow cascading effects (A→B→C).                                                                                                        |
| **5. LOGICAL_EXCLUSION_RULES**              | Defines impossible combinations.                                       | Prevents invalid or contradictory records. Be careful — too many can halt generation.                                                                 |

---

## 6. Troubleshooting

### Common Issue

**Symptom:**
The script runs very slowly or stops early with:

```
Warning: Only generated 150 valid samples.
Consider making exclusion rules less strict.
```

**Cause:**
Overly restrictive or contradictory rules — especially in `LOGICAL_EXCLUSION_RULES`.

**Solution:**

1. Review exclusion rules for overreach.
2. Check for contradictions between rule sets.
3. Temporarily comment out complex rules to isolate the issue.

---

## License & Attribution

This project is intended for educational and research purposes.
You are free to modify and use it for internal or academic applications.

---

**Author:** [Your Name]
**Version:** 1.0
**Filename:** `script.py`
**Output:** `data.csv`
