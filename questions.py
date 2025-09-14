# questions.py
from typing import List, Dict

# Minimal question bank
QUESTION_BANK = [
    {
        "id": "q1",
        "skill": "Foundations",
        "difficulty": "easy",
        "prompt": "What is the difference between relative and absolute cell references? Provide an example of each.",
        "type": "open",
        "points": 10,
        "sample_answer": "Relative references adjust when copied (e.g., A1). Absolute references use $ to lock row or column (e.g., $A$1). Example: =A1*2 (relative) vs =$A$1*2 (absolute)."
    },
    {
        "id": "q2",
        "skill": "Formulas",
        "difficulty": "easy",
        "prompt": "Write a formula to compute the 3rd largest value in range B2:B20.",
        "type": "objective",
        "points": 10,
        "sample_answer": "=LARGE(B2:B20,3)"
    },
    {
        "id": "q3",
        "skill": "Lookup",
        "difficulty": "medium",
        "prompt": "How would you find the value in column C where column A equals 'Widget' and column B equals the max date? Describe steps or formula.",
        "type": "open",
        "points": 15,
        "sample_answer": "Use FILTER or INDEX/MATCH with MAX. Example with FILTER: =INDEX(FILTER(C:C, (A:A=\"Widget\")*(B:B=MAXIFS(B:B, A:A, \"Widget\"))),1)"
    },
    {
        "id": "q4",
        "skill": "Pivot",
        "difficulty": "medium",
        "prompt": "Given sales data with columns Date, Region, Product, Sales — describe how to get monthly sales per region using a Pivot Table.",
        "type": "open",
        "points": 15,
        "sample_answer": "Insert PivotTable -> Rows: Region, Columns: Month (group Date by Month), Values: Sum of Sales."
    }
]
