# Python Fundamentals

A collection of Python exercises focused on improving programming fluency, logical thinking, and independent problem-solving.

## Day 01 — Lists, Dictionaries and Comprehensions

### Problems Solved

| No. | Problem | Concepts Practiced |
|-----|---------|-------------------|
| 01 | Student Performance Analysis | Lists, dictionaries, loops, aggregation, maximum tracking |
| 02 | Document Filtering | Nested data structures, filtering, accumulation |
| 03 | Employee Data Analysis | List comprehensions, Boolean conditions, multiple conditions |
| 04 | Model Accuracy Analysis | Dictionary comprehensions, filtering, conditional expressions |

### Concepts Covered

- Accessing and manipulating lists and dictionaries
- Iterating through lists of dictionaries
- Finding maximum values without built-in functions
- Accumulating values using loops
- List and dictionary comprehensions
- Conditional expressions (ternary operator)
- Filtering and transforming data
- Truthy and falsy values
- Introduction to time and space complexity

### Key Takeaways

- Initialize maximum and minimum values using actual elements from a non-empty collection.
- Understand the difference between `None` and an empty string (`""`).
- Identify all logical conditions before implementing a requirement.
- Distinguish between filtering elements and transforming values.
- Inspect unfamiliar data structures using `type()` and `print()`.
- Use descriptive variable names and consistent formatting.

---

## Day 02 — Dictionary Operations and Frequency Counting

### Problems Solved

| No. | Problem | Concepts Practiced |
|-----|---------|-------------------|
| 05 | Product Inventory Analysis | Multiple-condition filtering, comprehensions, nested conditional expressions |
| 06 | Word Frequency Counter | Dictionary operations, frequency counting, hash maps, maximum tracking |

### Concepts Covered

- Nested conditional expressions
- Truthy and falsy values in conditional statements
- Dictionary insertion and value updates
- Dictionary membership checking using `in` and `not in`
- Dictionary iteration using `.keys()`, `.values()` and `.items()`
- Frequency counting using hash maps
- Maximum value tracking and initialization
- Handling ties using comparison operators
- Time and space complexity of frequency counting

### Key Takeaways

- Non-empty collections are truthy regardless of the values they contain.
- Dictionary keys are unique, and assigning an existing key overwrites its value.
- Use dictionaries to maintain individual frequency counters.
- Choose initial values based on the possible range of input data.
- Use `>` to retain the first maximum and `>=` to retain the last maximum when handling ties with valid initialization.
- Avoid unnecessary nested loops when dictionary lookups can simplify the solution.
- Dictionary-based frequency counting has an average time complexity of O(n) and space complexity of O(k), where k is the number of unique elements.

---

## Day 03 — Server Log Analysis and Frequency Tracking

### Problems Solved

| No. | Problem | Concepts Practiced |
|-----|---------|-------------------|
| 07 | Server Log Analysis | Frequency counting, minimum and maximum tracking, conditional filtering, percentage calculation |

### Concepts Covered

- Applying frequency counting to server logs
- Counting unique elements using dictionaries
- Finding minimum and maximum frequencies without built-in functions
- Tracking minimum and maximum values in a single traversal
- Using positive infinity (`float("inf")`) for minimum initialization
- Filtering dictionary entries using list comprehensions
- Calculating percentage distributions using dictionary comprehensions
- String formatting using f-strings
- Identifying logical errors and edge cases
- Analyzing time and space complexity

### Key Takeaways

- Avoid hardcoding initial values when the input range is unknown.
- Use positive infinity to initialize minimum tracking for finite numerical values.
- Use independent `if` statements when both conditions need to be evaluated.
- Avoid shadowing Python built-in names such as `dict`, `list` and `str`.
- Use descriptive and consistent variable names to prevent unintended behavior.
- Correct output for a single dataset does not guarantee correct logic.
- Verify algorithms using different input orders, identical values and single-element inputs.
- Minimum and maximum tracking can be performed in a single traversal with O(k) time and O(1) auxiliary space, where k is the number of unique elements.

---

## Day 04 — String Manipulation and Text Analysis

### Problems Solved

| No. | Problem | Concepts Practiced |
|-----|---------|-------------------|
| 08 | Text Analysis and Preprocessing | String manipulation, text normalization, punctuation removal, word frequency analysis |
| 09 | Multiple Maximum Frequencies | Frequency counting, dictionary iteration, handling ties, conditional filtering |

### Concepts Covered

- String immutability
- Built-in string methods such as `.lower()`, `.upper()`, `.strip()`, `.replace()`, `.split()` and `.join()`
- Text normalization and punctuation removal
- Applying sequential transformations while preserving intermediate results
- Converting raw text into individual words
- Word frequency analysis using dictionaries
- Mapping unique words to their character lengths
- Dictionary iteration and tuple unpacking
- Identifying multiple elements with the same maximum frequency
- Extracting elements that occur exactly once
- Value equality (`==`) versus object identity (`is`)

### Key Takeaways

- Python strings are immutable, and string methods return new string values without modifying the original input.
- Each preprocessing step should use the output of the previous step when transformations need to accumulate.
- Lowercase normalization helps prevent different capitalizations of the same word from being counted separately.
- Distinguish between string literals and variables when performing string operations.
- Iterating directly over a dictionary returns its keys.
- Use `.values()` when only values are required and `.items()` when both keys and values are needed.
- Dictionary `.items()` returns a view of key-value pairs that can be unpacked during iteration.
- Use `==` for value comparison and `is` for object identity comparison.
- Store matching elements in a collection when multiple elements share the maximum frequency.
- Finding all maximum-frequency elements using a frequency dictionary takes O(n) average time and O(k) space, where k is the number of unique elements.

---

## Day 05 — Document Validation and Nested Dictionaries

### Problems Solved

| No. | Problem | Concepts Practiced |
|-----|---------|-------------------|
| 10 | Document Cleaning and Validation | Nested dictionaries, whitespace handling, data validation, shallow copying, metadata preservation |

### Additional Practice

- Truthy and falsy values revision
- String manipulation and Boolean evaluation
- Nested dictionary access and modification
- Mutable objects, shared references and shallow copying

### Concepts Covered

- Removing leading and trailing whitespace using `.strip()`
- Understanding empty strings, whitespace-only strings and `None`
- Boolean evaluation using `bool()` and `not`
- Logical operators and short-circuit evaluation
- Checking missing values using `is None` and `is not None`
- Inspecting string representations using `repr()`
- Accessing and modifying nested dictionaries
- Understanding mutable objects and shared references
- Shallow copying using `.copy()`
- Preserving original data during transformations
- Calculating word counts using `len()` and `.split()`
- Constructing lists of nested dictionaries
- Dictionary comprehensions over lists of dictionaries
- Understanding `TypeError`, `KeyError` and logical errors

### Key Takeaways

- Whitespace-only strings are truthy until their whitespace is removed.
- The `.strip()` method returns a string, including an empty string when no characters remain.
- Use `not text.strip()` to identify empty or whitespace-only strings.
- Use `is None` to identify missing values without incorrectly treating valid values such as `0` as missing.
- Short-circuit evaluation can prevent invalid operations by skipping unnecessary conditions.
- Assigning a mutable object to another variable creates a shared reference.
- Shallow copying creates a new outer collection while retaining references to nested objects.
- Copy nested dictionaries separately when their contents need to be modified independently.
- Preserve original data by constructing new records during preprocessing.
- Identify the data type at each level before accessing nested elements.
- Lists are accessed using integer indices, while dictionaries are accessed using keys.
- Iterate directly over a list of dictionaries to access individual records.
- Use `.items()` when iterating through the key-value pairs of a dictionary.
- Distinguish between runtime errors and logical errors when debugging.

---

## Overall Progress

- [x] List and dictionary manipulation
- [x] List comprehensions
- [x] Dictionary comprehensions
- [x] Conditional filtering and transformation
- [x] Nested conditional expressions
- [x] Truthy and falsy values
- [x] Dictionary operations and iteration
- [x] Frequency counting
- [x] Minimum and maximum tracking
- [x] Single-pass minimum and maximum tracking
- [x] Percentage distribution calculation
- [x] String formatting using f-strings
- [x] Handling multiple elements with equal maximum frequencies
- [x] String manipulation and normalization
- [x] String immutability
- [x] Basic text preprocessing
- [x] Tuple unpacking during dictionary iteration
- [x] Value equality and object identity
- [x] Boolean and short-circuit evaluation
- [x] Missing value and whitespace validation
- [x] Mutable objects and shared references
- [x] Shallow copying
- [x] Nested dictionary access and manipulation
- [x] Document cleaning and validation
- [x] Metadata preservation
- [ ] Deep copying
- [ ] Sets and tuples
- [ ] Functions and modular programming
- [ ] Advanced nested data structures
- [ ] Exception handling
- [ ] File handling
- [ ] Time and space complexity fundamentals