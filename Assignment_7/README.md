# Assignment 7 - Random and Statistics

This assignment demonstrates Python's `random` and `statistics` modules for generating random data and performing statistical analysis.

## Questions Overview

### Q1: Random Letter Selection
- Randomly selects 100 letters from 'a' to 'z' using `random.choice()`
- Displays results as both a string and list

### Q2: Letter Count
- Generates 100 random letters
- Counts how many times each letter appears using `Counter`
- Displays sorted letter counts

### Q3: Letter Frequency
- Generates 100 random letters
- Calculates frequency of each letter (count / 100)
- Displays frequencies with 2 decimal precision

### Q4: Lowest Appearance
- Generates 100 random letters
- Identifies the letter(s) with the lowest appearance count
- Displays all counts and highlights the minimum

### Q5: Team Assignment
- Uses `random.shuffle()` to randomly assign 8 students into 4 teams
- Each team contains 2 students
- Example: Team A: John, Riya

### Q6: Wheel Spin Simulation
- Simulates spinning a 6-segment wheel 2,000 times
- Uses `random.randint(1, 6)` to generate results
- Displays:
  - Count and percentage for each segment
  - Statistical measures (mean, median, mode, standard deviation)
  - Highest and lowest appearance segments

### Q7: Test Score Analysis
- Generates 50 random test scores (0-100)
- Performs comprehensive statistical analysis:
  - Mean, median, mode, standard deviation, variance
  - Minimum, maximum, range
  - Grade distribution (A, B, C, D, F)

### Q8: Dice Roll Simulation
- Simulates rolling two dice 1,000 times
- Displays:
  - Count and frequency distribution with bar charts
  - Statistical measures
  - Most and least common sums
  - Theoretical vs actual probabilities comparison

## Running the Solutions

### Individual Questions
```bash
python Q1.py
python Q2.py
# ... etc
```

### Run All Tests
```bash
python test_all.py
```

## Key Concepts Demonstrated

1. **Random Module**:
   - `random.choice()` - Select random elements
   - `random.randint()` - Generate random integers
   - `random.shuffle()` - Randomly rearrange lists

2. **Statistics Module**:
   - `statistics.mean()` - Calculate average
   - `statistics.median()` - Find middle value
   - `statistics.mode()` - Find most common value
   - `statistics.stdev()` - Calculate standard deviation
   - `statistics.variance()` - Calculate variance

3. **Data Analysis**:
   - Using `Counter` for frequency counting
   - Probability calculations
   - Distribution analysis
   - Comparative analysis (theoretical vs actual)

## Example Output

Each solution provides formatted output with:
- Clear headers and separators
- Organized data presentation
- Statistical summaries
- Visual representations (bar charts for Q8)

## Testing

All solutions have been tested and produce correct output. The `test_all.py` script runs all questions sequentially for comprehensive verification.
