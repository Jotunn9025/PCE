import csv
import random
import math

# --- 1. Define Survey Questions & Categories ---

CATEGORICAL_QUESTIONS = {
    'Age': ['Under 18', '18-24', '25-34', '34-44', '45 and above'],
    'Gender': ['Male', 'Female'],
    'Education': ['10th pass or below', '12th pass or below', 'Graduate', 'Post graduate & above'],
    'Occupation': ['Student', 'Business', 'Service', 'Unemployed', 'Retired'],
    'Monthly_Income': ['Less than 50k', '50k-99k', '1L - 1.99L', '2L and above'],
    'Religion': ['Hindu', 'Muslim', 'Christian', 'Sikh', 'Buddhist', 'Other'],
    'Primary_News_Source': ['Social Media', 'News Channels', 'Newspapers', 'Friends & Family', 'Other']
}

LIKERT_QUESTIONS = [
    'Q1_Interest_in_Politics', 'Q2_Avoid_Discussions', 'Q3_Politics_Complex', 
    'Q4_Politics_Disconnected', 'Q5_Vote_Makes_No_Difference',
    'Q6_Politicians_Work_for_Good', 'Q7_Govt_Sincere_Efforts', 'Q8_Reps_Voice_Concerns', 
    'Q9_Parties_Focus_on_Power', 'Q10_Corruption_Unavoidable',
    'Q11_Religion_Uniting_Force', 'Q12_Religion_Inspires_Politicians', 'Q13_Cannot_Separate_Religion_Politics', 
    'Q14_Religion_Influences_Voting', 'Q15_Religion_Harms_Secularism', 'Q16_Religion_Leads_to_Extremism',
]

# --- 2. Define Rule Sets for Data Generation ---

# Rule Set 1: Weighted Demographic Distributions
# Defines the base probability for each demographic option, making the overall sample reflect a specific population structure.
# If a category is not listed, it assumes equal probability for all its options.
WEIGHTED_DEMOGRAPHIC_DISTRIBUTIONS = {
    'Age': {'options': ['Under 18', '18-24', '25-34', '34-44', '45 and above'], 'weights': [5, 30, 35, 20, 10]},
    'Primary_News_Source': {'options': ['Social Media', 'News Channels', 'Newspapers', 'Friends & Family', 'Other'], 'weights': [40, 30, 15, 10, 5]},
    'Religion': {'options': ['Hindu', 'Muslim', 'Christian', 'Sikh', 'Buddhist', 'Other'], 'weights': [75, 15, 4, 2, 1, 3]}
}

# Rule Set 2: Categorical-to-Categorical Associations
# Makes demographic profiles more realistic by linking categorical variables together.
# Format: ([('Condition_Category', 'Condition_Value')], 'Target_Category', {'options': [...], 'weights': [...]})
CATEGORICAL_TO_CATEGORICAL_RULES = [
    # If Occupation is 'Student', their income is almost always low.
    ([('Occupation', 'Student')], 'Monthly_Income', {'options': ['Less than 50k', '50k-99k'], 'weights': [95, 5]}),
    # If Education is 'Post graduate & above', their income is likely to be higher.
    ([('Education', 'Post graduate & above')], 'Monthly_Income', {'options': ['50k-99k', '1L - 1.99L', '2L and above'], 'weights': [20, 40, 10]}),
]

# Rule Set 3: Categorical-Likert Association Rules (using Normal Distribution)
# This is the core logic linking demographics to Likert scale responses. Renamed as requested.
DEFAULT_LIKERT_DISTRIBUTION = {'mean': 3.0, 'std_dev': 1.2}
CATEGORICAL_LIKERT_ASSOCIATION_RULES = {
    'Q5_Vote_Makes_No_Difference': [
        ([('Age', '18-24')], {'mean': 4.0, 'std_dev': 0.8}),
        ([('Age', '45 and above')], {'mean': 2.0, 'std_dev': 1.0}),
    ],
    'Q3_Politics_Complex': [
        ([('Education', 'Post graduate & above')], {'mean': 2.2, 'std_dev': 1.0}),
        ([('Education', '10th pass or below')], {'mean': 4.1, 'std_dev': 0.9}),
    ],
    'Q10_Corruption_Unavoidable': [
        ([('Occupation', 'Business'), ('Monthly_Income', '2L and above')], {'mean': 4.5, 'std_dev': 0.7}),
    ],
}

# Rule Set 4: Inter-Likert Correlations
# Models a person's consistent line of thinking. An answer to one question influences another.
# Format: ('Condition_Question', 'Operator', Condition_Value, 'Target_Question', {'mean': M, 'std_dev': S})
INTER_LIKERT_CORRELATION_RULES = [
    # If a person feels politics is disconnected (Q4 >= 4), they are much more likely to feel their vote doesn't matter (Q5).
    ('Q4_Politics_Disconnected', '>=', 4, 'Q5_Vote_Makes_No_Difference', {'mean': 4.5, 'std_dev': 0.7}),
    # If a person thinks politicians work for the country (Q6 <= 2), they are more likely to trust government efforts (Q7).
    ('Q6_Politicians_Work_for_Good', '<=', 2, 'Q7_Govt_Sincere_Efforts', {'mean': 2.1, 'std_dev': 0.8}),
]

# Rule Set 5: Logical Exclusion Rules
# Defines impossible combinations. Any generated sample matching these will be discarded and regenerated.
# Format: [('Category1', 'Value1'), ('Category2', 'Value2'), ...]
LOGICAL_EXCLUSION_RULES = [
    [('Age', 'Under 18'), ('Occupation', 'Retired')],
    [('Age', 'Under 18'), ('Education', 'Graduate')],
    [('Age', 'Under 18'), ('Education', 'Post graduate & above')],
    [('Age', '18-24'), ('Education', 'Post graduate & above')],
]

# --- 3. Data Generation Logic ---

def get_likert_distribution(sample, question):
    """Finds the correct mean and std_dev from demographic rules."""
    if question in CATEGORICAL_LIKERT_ASSOCIATION_RULES:
        for conditions, distribution in reversed(CATEGORICAL_LIKERT_ASSOCIATION_RULES[question]):
            if all(sample.get(cat) == val for cat, val in conditions):
                return distribution
    return DEFAULT_LIKERT_DISTRIBUTION

def generate_likert_response(mean, std_dev):
    """Generates a single Likert response from a normal distribution, clamped to the 1-5 scale."""
    value = random.gauss(mean, std_dev)
    return max(1, min(5, int(round(value))))

def is_sample_valid(sample):
    """Checks a sample against the logical exclusion rules."""
    for rule in LOGICAL_EXCLUSION_RULES:
        if all(sample.get(cat) == val for cat, val in rule):
            return False # This sample violates a rule
    return True

def generate_sample():
    """Generates a single, complex sample following all rule sets."""
    sample = {}

    # Part 1: Generate Demographics
    # First pass: Generate all categories based on base weights
    for question, options in CATEGORICAL_QUESTIONS.items():
        if question in WEIGHTED_DEMOGRAPHIC_DISTRIBUTIONS:
            dist = WEIGHTED_DEMOGRAPHIC_DISTRIBUTIONS[question]
            sample[question] = random.choices(dist['options'], weights=dist['weights'], k=1)[0]
        else:
            sample[question] = random.choice(options)

    # Second pass: Apply categorical-to-categorical rules to refine the profile
    for conditions, target_cat, dist in CATEGORICAL_TO_CATEGORICAL_RULES:
        if all(sample.get(cond_cat) == cond_val for cond_cat, cond_val in conditions):
            sample[target_cat] = random.choices(dist['options'], weights=dist['weights'], k=1)[0]

    # Part 2: Generate Likert Responses
    # First pass: Generate initial responses based on demographics
    for question in LIKERT_QUESTIONS:
        distribution = get_likert_distribution(sample, question)
        sample[question] = generate_likert_response(distribution['mean'], distribution['std_dev'])

    # Second pass: Apply inter-likert correlations to refine responses.
    # We loop twice to allow correlations to cascade (e.g., A influences B, which influences C).
    for _ in range(2):
        for cond_q, op_str, cond_val, target_q, new_dist in INTER_LIKERT_CORRELATION_RULES:
            op_map = {'>=': lambda a, b: a >= b, '<=': lambda a, b: a <= b, '==': lambda a, b: a == b}
            if op_str in op_map and op_map[op_str](sample[cond_q], cond_val):
                sample[target_q] = generate_likert_response(new_dist['mean'], new_dist['std_dev'])

    return sample

def generate_dataset(num_samples):
    """Generates a full dataset, ensuring all samples are valid."""
    valid_samples = []
    max_attempts = num_samples * 20  # Safety break to prevent infinite loops

    while len(valid_samples) < num_samples and len(valid_samples) < max_attempts:
        sample = generate_sample()
        if is_sample_valid(sample):
            valid_samples.append(sample)
    
    if len(valid_samples) < num_samples:
        print(f"Warning: Only generated {len(valid_samples)} valid samples. Consider making exclusion rules less strict.")

    return valid_samples

# --- 4. Main Execution ---

if __name__ == "__main__":
    NUMBER_OF_SAMPLES = 250
    OUTPUT_FILE = 'data.csv'

    print(f"Generating {NUMBER_OF_SAMPLES} samples with comprehensive rules...")
    
    survey_data = generate_dataset(NUMBER_OF_SAMPLES)
    
    if survey_data:
        headers = list(CATEGORICAL_QUESTIONS.keys()) + LIKERT_QUESTIONS
        with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(survey_data)
        print(f"Successfully generated and saved data to {OUTPUT_FILE}")
    else:
        print("No valid data was generated.")