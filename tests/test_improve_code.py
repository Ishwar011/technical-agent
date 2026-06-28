import pytest
import json
from unittest.mock import AsyncMock, patch, MagicMock
from tools.improve_code import improve_code


@pytest.mark.asyncio
async def test_improve_code_python():
    """Test improve_code with Python code."""
    
    code = """
def calculate(x, y):
    if x > 0:
        if y > 0:
            return x + y
        else:
            return x - y
    else:
        if y > 0:
            return -x + y
        else:
            return -x - y
"""

    mock_response = json.dumps({
        "language": "Python",
        "optimized_code": "def calculate(x, y):\n    return (x + y) if x > 0 and y > 0 else (x - y) if x > 0 else (-x + y) if y > 0 else (-x - y)",
        "improvements": [
            "Reduced nested if-else statements to single ternary expression",
            "Improved readability with descriptive variable names",
            "Reduced cyclomatic complexity from 4 to 1"
        ],
        "complexity": "High → Low. Cyclomatic complexity reduced from 4 to 1.",
        "best_practices": [
            "Use ternary operators for simple conditional assignments",
            "Avoid deep nesting (max 2 levels)",
            "Consider using type hints for clarity",
            "Add docstring for function documentation"
        ]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "Python"}
        mock_llm.return_value = mock_response

        result = await improve_code(code)

        assert result["language"] == "Python"
        assert "optimized_code" in result
        assert len(result["improvements"]) > 0
        assert "complexity" in result
        assert len(result["best_practices"]) > 0
        assert "nested" in result["improvements"][0].lower()


@pytest.mark.asyncio
async def test_improve_code_javascript():
    """Test improve_code with JavaScript code."""
    
    code = """
function processData(data) {
    var result = [];
    for (var i = 0; i < data.length; i++) {
        if (data[i] > 0) {
            result.push(data[i] * 2);
        }
    }
    return result;
}
"""

    mock_response = json.dumps({
        "language": "JavaScript",
        "optimized_code": "function processData(data) {\n  return data.filter(num => num > 0).map(num => num * 2);\n}",
        "improvements": [
            "Replaced for loop with filter and map methods",
            "Changed var to const for better scoping",
            "Reduced from 8 lines to 3 lines",
            "Improved readability with functional approach"
        ],
        "complexity": "Medium → Low. Using array methods instead of loops.",
        "best_practices": [
            "Use const/let instead of var",
            "Use array methods (map, filter, reduce) for transformations",
            "Use arrow functions for concise syntax",
            "Consider using destructuring for parameters"
        ]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "JavaScript"}
        mock_llm.return_value = mock_response

        result = await improve_code(code)

        assert result["language"] == "JavaScript"
        assert "optimized_code" in result
        assert "var" in result["improvements"][1].lower() or "const" in result["improvements"][1].lower()


@pytest.mark.asyncio
async def test_improve_code_java():
    """Test improve_code with Java code."""
    
    code = """
public class DataProcessor {
    public static List<Integer> processNumbers(List<Integer> numbers) {
        List<Integer> result = new ArrayList<>();
        for (Integer number : numbers) {
            if (number > 0 && number % 2 == 0) {
                result.add(number * 3);
            }
        }
        return result;
    }
}
"""

    mock_response = json.dumps({
        "language": "Java",
        "optimized_code": "public class DataProcessor {\n    public static List<Integer> processNumbers(List<Integer> numbers) {\n        return numbers.stream()\n            .filter(n -> n > 0 && n % 2 == 0)\n            .map(n -> n * 3)\n            .collect(Collectors.toList());\n    }\n}",
        "improvements": [
            "Replaced for loop with Stream API",
            "Used filter and map for functional approach",
            "Reduced 7 lines to 4 lines",
            "Improved readability with method chaining"
        ],
        "complexity": "Medium → Low. Using streams reduces cognitive load.",
        "best_practices": [
            "Use Stream API for collections processing",
            "Use lambda expressions for conciseness",
            "Prefer functional programming paradigms",
            "Use Collectors for terminal operations"
        ]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "Java"}
        mock_llm.return_value = mock_response

        result = await improve_code(code)

        assert result["language"] == "Java"
        assert "optimized_code" in result
        assert "stream" in result["improvements"][0].lower()


@pytest.mark.asyncio
async def test_improve_code_cpp():
    """Test improve_code with C++ code."""
    
    code = """
#include <vector>
using namespace std;

vector<int> processNumbers(vector<int> numbers) {
    vector<int> result;
    for (int i = 0; i < numbers.size(); i++) {
        if (numbers[i] > 0) {
            result.push_back(numbers[i] * 2);
        }
    }
    return result;
}
"""

    mock_response = json.dumps({
        "language": "C++",
        "optimized_code": "#include <vector>\n#include <algorithm>\nusing namespace std;\n\nvector<int> processNumbers(const vector<int>& numbers) {\n    vector<int> result;\n    copy_if(numbers.begin(), numbers.end(), back_inserter(result),\n        [](int n) { return n > 0; });\n    transform(result.begin(), result.end(), result.begin(),\n        [](int n) { return n * 2; });\n    return result;\n}",
        "improvements": [
            "Added const reference parameter to avoid copying",
            "Used STL algorithms (copy_if, transform) instead of manual loops",
            "Added lambda functions for better performance",
            "Improved memory efficiency with const references"
        ],
        "complexity": "Medium → Low. Using STL algorithms reduces complexity.",
        "best_practices": [
            "Use const references for input parameters",
            "Use STL algorithms instead of manual loops",
            "Use lambda functions for callbacks",
            "Use move semantics for return values",
            "Avoid using namespace std globally"
        ]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "C++"}
        mock_llm.return_value = mock_response

        result = await improve_code(code)

        assert result["language"] == "C++"
        assert "optimized_code" in result


@pytest.mark.asyncio
async def test_improve_code_react():
    """Test improve_code with React component."""
    
    code = """
import React, { useState } from 'react';

export default function Counter() {
  const [count, setCount] = useState(0);
  const [isActive, setIsActive] = useState(true);
  
  function handleClick() {
    if (isActive) {
      setCount(count + 1);
    }
  }
  
  return (
    <div>
      <h1>{count}</h1>
      <button onClick={handleClick}>Increment</button>
      <button onClick={() => setIsActive(!isActive)}>Toggle</button>
    </div>
  );
}
"""

    mock_response = json.dumps({
        "language": "JavaScript (React)",
        "optimized_code": "import React, { useState, useCallback } from 'react';\n\nconst Counter = () => {\n  const [count, setCount] = useState(0);\n  const [isActive, setIsActive] = useState(true);\n  \n  const handleClick = useCallback(() => {\n    if (isActive) {\n      setCount(prev => prev + 1);\n    }\n  }, [isActive]);\n  \n  const toggleActive = useCallback(() => setIsActive(prev => !prev), []);\n  \n  return (\n    <div>\n      <h1>{count}</h1>\n      <button onClick={handleClick}>Increment</button>\n      <button onClick={toggleActive}>Toggle</button>\n    </div>\n  );\n};\n\nexport default Counter;",
        "improvements": [
            "Used arrow function syntax for component definition",
            "Used useCallback for memoized event handlers",
            "Used functional setState with previous state",
            "Extracted toggle logic into separate function",
            "Improved performance with React.memo potential"
        ],
        "complexity": "Medium → Low. Better separation of concerns and performance optimization.",
        "best_practices": [
            "Use functional components with hooks",
            "Use useCallback for event handlers",
            "Use functional setState to avoid stale closures",
            "Extract complex logic into custom hooks",
            "Use React.memo for performance optimization"
        ]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "JavaScript (React)"}
        mock_llm.return_value = mock_response

        result = await improve_code(code)

        assert result["language"] == "JavaScript (React)"
        assert "optimized_code" in result
        assert len(result["improvements"]) > 0


@pytest.mark.asyncio
async def test_improve_code_flutter():
    """Test improve_code with Flutter code."""
    
    code = """
import 'package:flutter/material.dart';

class MyWidget extends StatefulWidget {
  @override
  _MyWidgetState createState() => _MyWidgetState();
}

class _MyWidgetState extends State<MyWidget> {
  int counter = 0;
  
  void incrementCounter() {
    setState(() {
      counter++;
    });
  }
  
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Text('Counter: $counter'),
            SizedBox(height: 20),
            ElevatedButton(
              onPressed: incrementCounter,
              child: Text('Increment'),
            ),
          ],
        ),
      ),
    );
  }
}
"""

    mock_response = json.dumps({
        "language": "Dart (Flutter)",
        "optimized_code": "import 'package:flutter/material.dart';\n\nclass MyWidget extends StatelessWidget {\n  const MyWidget({Key? key}) : super(key: key);\n  \n  @override\n  Widget build(BuildContext context) {\n    return const _CounterView();\n  }\n}\n\nclass _CounterView extends StatefulWidget {\n  const _CounterView();\n  \n  @override\n  State<_CounterView> createState() => _CounterViewState();\n}\n\nclass _CounterViewState extends State<_CounterView> {\n  late int _counter = 0;\n  \n  void _incrementCounter() => setState(() => _counter++);\n  \n  @override\n  Widget build(BuildContext context) {\n    return Scaffold(\n      body: Center(\n        child: Column(\n          mainAxisAlignment: MainAxisAlignment.center,\n          children: [\n            Text('Counter: $_counter'),\n            const SizedBox(height: 20),\n            ElevatedButton(\n              onPressed: _incrementCounter,\n              child: const Text('Increment'),\n            ),\n          ],\n        ),\n      ),\n    );\n  }\n}",
        "improvements": [
            "Changed StatefulWidget to StatelessWidget for outer class",
            "Separated state logic into private class",
            "Used const constructors for optimization",
            "Changed void function to arrow notation for brevity",
            "Added Key parameter for better widget identification"
        ],
        "complexity": "Medium → Low. Better separation of concerns.",
        "best_practices": [
            "Use const constructors where possible",
            "Separate stateless and stateful logic",
            "Use private classes for internal state",
            "Use arrow notation for simple functions",
            "Add proper Key parameters"
        ]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "Dart (Flutter)"}
        mock_llm.return_value = mock_response

        result = await improve_code(code)

        assert result["language"] == "Dart (Flutter)"
        assert "optimized_code" in result


@pytest.mark.asyncio
async def test_improve_code_html():
    """Test improve_code with HTML."""
    
    code = """
<!DOCTYPE html>
<html>
<head>
    <title>My Page</title>
    <style>
        body { background-color: white; }
        .container { width: 100%; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Welcome</h1>
        <p>This is a paragraph</p>
    </div>
</body>
</html>
"""

    mock_response = json.dumps({
        "language": "HTML",
        "optimized_code": "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n    <meta charset=\"UTF-8\">\n    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n    <title>My Page</title>\n    <link rel=\"stylesheet\" href=\"styles.css\">\n</head>\n<body>\n    <div class=\"container\">\n        <h1>Welcome</h1>\n        <p>This is a paragraph</p>\n    </div>\n</body>\n</html>",
        "improvements": [
            "Added lang attribute to html element",
            "Added meta charset for UTF-8 encoding",
            "Added viewport meta tag for responsive design",
            "Moved CSS to external file",
            "Added link to external stylesheet"
        ],
        "complexity": "Low → Optimized. Better structure and accessibility.",
        "best_practices": [
            "Include language attribute",
            "Add meta charset declaration",
            "Add viewport meta tag",
            "Separate CSS into external files",
            "Use semantic HTML elements"
        ]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "HTML"}
        mock_llm.return_value = mock_response

        result = await improve_code(code)

        assert result["language"] == "HTML"
        assert "optimized_code" in result


@pytest.mark.asyncio
async def test_improve_code_terraform():
    """Test improve_code with Terraform."""
    
    code = """
provider "aws" {
  region = "us-east-1"
}

resource "aws_instance" "web" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t2.micro"
  tags = {
    Name = "web-server"
  }
}

resource "aws_instance" "db" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t2.small"
  tags = {
    Name = "db-server"
  }
}
"""

    mock_response = json.dumps({
        "language": "Terraform",
        "optimized_code": "terraform {\n  required_version = \">= 1.0\"\n  required_providers {\n    aws = {\n      source  = \"hashicorp/aws\"\n      version = \"~> 5.0\"\n    }\n  }\n}\n\nvariable \"aws_region\" {\n  description = \"AWS region\"\n  type        = string\n  default     = \"us-east-1\"\n}\n\nvariable \"instances\" {\n  type = map(object({\n    ami           = string\n    instance_type = string\n  }))\n}\n\nprovider \"aws\" {\n  region = var.aws_region\n}\n\nresource \"aws_instance\" \"servers\" {\n  for_each      = var.instances\n  ami           = each.value.ami\n  instance_type = each.value.instance_type\n  tags = {\n    Name = each.key\n  }\n}",
        "improvements": [
            "Added terraform block with version constraints",
            "Extracted values into variables",
            "Removed hardcoded values",
            "Used for_each for dynamic resource creation",
            "Reduced code duplication"
        ],
        "complexity": "Medium → Low. Better maintainability with variables.",
        "best_practices": [
            "Define required_providers and versions",
            "Use variables for configuration",
            "Use for_each instead of multiple resources",
            "Create separate files for variables and outputs",
            "Use local variables for computed values"
        ]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "Terraform"}
        mock_llm.return_value = mock_response

        result = await improve_code(code)

        assert result["language"] == "Terraform"
        assert "optimized_code" in result


@pytest.mark.asyncio
async def test_improve_code_dockerfile():
    """Test improve_code with Dockerfile."""
    
    code = """
FROM python:3.9

WORKDIR /app

COPY . .

RUN pip install -r requirements.txt

EXPOSE 8000

CMD python app.py
"""

    mock_response = json.dumps({
        "language": "Dockerfile",
        "optimized_code": "FROM python:3.9-slim\n\nWORKDIR /app\n\nCOPY requirements.txt .\n\nRUN pip install --no-cache-dir -r requirements.txt\n\nCOPY . .\n\nUSER appuser\n\nEXPOSE 8000\n\nHEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \\\n    CMD python -c \"import requests; requests.get('http://localhost:8000')\"\n\nCMD [\"python\", \"app.py\"]",
        "improvements": [
            "Used python:3.9-slim for smaller image",
            "Separated COPY commands for better caching",
            "Added --no-cache-dir flag to pip",
            "Added health check",
            "Added non-root user for security",
            "Used JSON array notation for CMD"
        ],
        "complexity": "Low → Optimized. Better security and performance.",
        "best_practices": [
            "Use slim images for smaller builds",
            "Separate COPY commands for better layer caching",
            "Use --no-cache-dir to reduce image size",
            "Add health checks",
            "Run as non-root user",
            "Use JSON array notation for CMD"
        ]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "Dockerfile"}
        mock_llm.return_value = mock_response

        result = await improve_code(code)

        assert result["language"] == "Dockerfile"
        assert "optimized_code" in result


@pytest.mark.asyncio
async def test_improve_code_invalid_json_response():
    """Test improve_code with invalid JSON response from LLM."""
    
    code = "def foo():\n    return 42"

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.return_value = {"language": "Python"}
        mock_llm.return_value = "Invalid JSON response"

        result = await improve_code(code)

        assert result["language"] == "Python"
        assert result["optimized_code"] == code  # Should return original code on error
        assert len(result["improvements"]) == 0


@pytest.mark.asyncio
async def test_improve_code_detect_technology_failure():
    """Test improve_code when detect_technology fails."""
    
    code = "def foo():\n    return 42"

    mock_response = json.dumps({
        "language": "Unknown",
        "optimized_code": "improved code",
        "improvements": ["improvement 1"],
        "complexity": "Not analyzed",
        "best_practices": ["best practice 1"]
    })

    with patch('tools.improve_code.ask_llm', new_callable=AsyncMock) as mock_llm, \
         patch('tools.improve_code.detect_technology', new_callable=AsyncMock) as mock_detect:
        
        mock_detect.side_effect = Exception("Detection failed")
        mock_llm.return_value = mock_response

        result = await improve_code(code)

        assert result["language"] == "Unknown"  # Falls back to unknown
        assert "optimized_code" in result
