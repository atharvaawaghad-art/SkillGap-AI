
problems = {
    "Add Two Numbers": {
        "topic": "Basic Arithmetic",
        "difficulty": "Easy",
        "concepts": ["Basic Arithmetic", "Input/Output"],
        "description": "Read two integers and print their sum.",
        "example_input": "2 3",
        "example_output": "5",
        "starter_code": """#include <iostream>
using namespace std;

int main() {
    int a, b;
    cin >> a >> b;

    // Write your solution here

    return 0;
}""",
        "test_cases": [
            {"input": "2 3", "expected": "5"},
            {"input": "10 20", "expected": "30"},
            {"input": "-5 5", "expected": "0"}
        ]
    },

    "Two Sum": {
        "topic": "Arrays",
        "difficulty": "Easy",
        "concepts": ["Array Access", "Hash Maps"],
        "description": "Given n integers and a target, print the two indices whose values add up to the target. Assume exactly one solution exists.",
        "example_input": "4\n2 7 11 15\n9",
        "example_output": "0 1",
        "starter_code": """#include <iostream>
#include <vector>
#include <unordered_map>
using namespace std;

int main() {
    int n, target;
    cin >> n;

    vector<int> nums(n);
    for (int i = 0; i < n; i++) {
        cin >> nums[i];
    }

    cin >> target;

    // Write your solution here

    return 0;
}""",
        "test_cases": [
            {"input": "4\n2 7 11 15\n9", "expected": "0 1"},
            {"input": "3\n3 2 4\n6", "expected": "1 2"}
        ]
    },

    "Reverse a String": {
        "topic": "Strings",
        "difficulty": "Easy",
        "concepts": ["String Traversal"],
        "description": "Read a word and print it in reverse order.",
        "example_input": "hello",
        "example_output": "olleh",
        "starter_code": """#include <iostream>
#include <string>
using namespace std;

int main() {
    string s;
    cin >> s;

    // Write your solution here

    return 0;
}""",
        "test_cases": [
            {"input": "hello", "expected": "olleh"},
            {"input": "world", "expected": "dlrow"}
        ]
    },

    "Factorial Using Recursion": {
        "topic": "Recursion",
        "difficulty": "Easy",
        "concepts": ["Recursion Fundamentals", "Base Case"],
        "description": "Calculate the factorial of a non-negative integer using recursion.",
        "example_input": "5",
        "example_output": "120",
        "starter_code": """#include <iostream>
using namespace std;

int factorial(int n) {
    // Write your recursive function here
}

int main() {
    int n;
    cin >> n;

    cout << factorial(n);

    return 0;
}""",
        "test_cases": [
            {"input": "5", "expected": "120"},
            {"input": "0", "expected": "1"},
            {"input": "3", "expected": "6"}
        ]
    },

    "Binary Search": {
        "topic": "Searching",
        "difficulty": "Medium",
        "concepts": ["Array Access", "Binary Search"],
        "description": "Given a sorted array and a target, print the target's index. Print -1 if it is not found.",
        "example_input": "5\n1 3 5 7 9\n7",
        "example_output": "3",
        "starter_code": """#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, target;
    cin >> n;

    vector<int> nums(n);
    for (int i = 0; i < n; i++) {
        cin >> nums[i];
    }

    cin >> target;

    // Write your solution here

    return 0;
}""",
        "test_cases": [
            {"input": "5\n1 3 5 7 9\n7", "expected": "3"},
            {"input": "5\n1 3 5 7 9\n4", "expected": "-1"}
        ]
    }
}
