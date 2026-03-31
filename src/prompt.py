def prompt1(sample_data):
    return f"""
    ROLE: Act as a sales analyst

    TASK:
    1. Find the highest sales product
    2. Find the lowest sales product
    3. Identify top category
    4. Give 2 business insights

    OUTPUT FORMAT:
    - Highest Sales Product: 
    - Lowest Sales Product:
    - Top Category:
    - Insights:
        1.
        2.

    DATASET:
    {sample_data}
    """

def prompt2(sample_data):
    return f"""
    ROLE: Act as a data analyst

    TASK:
    1. Check data types
    2. Check missing values
    3. Identify numerical columns
    4. Suggest preprocessing steps

    OUTPUT FORMAT:
    - Data Types:
    - Missing Values:
    - Numerical Columns:
    - Preprocessing Steps:
        1.
        2.
        3.

    DATASET:
    {sample_data}
    """

def prompt3(sample_data):
    return f"""
    ROLE: Act as an ML engineer

    TASK:
    1. Is dataset ready for ML?
    2. Select target column
    3. Suggest ML model
    4. Select feature columns

    OUTPUT FORMAT:
    - ML Ready: Yes/No
    - Target Column:
    - Suggested Model:
    - Features:
        1.
        2.
        3.

    DATASET:
    {sample_data}
    """
