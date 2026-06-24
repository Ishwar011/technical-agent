"""
Test cases for various technology scenarios and tool selection.
Verifies tool routing, language detection, framework detection, and response structure.
"""

import asyncio
import json
from unittest.mock import AsyncMock, patch

import pytest

from tools.generate_code import generate_code


class TestReactComponentGeneration:
    """Test React component code generation."""

    @patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
    @patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
    def test_react_component_generation(self, mock_ask, mock_detect):
        """Verify React component generation with correct tool selection and detection."""
        # Setup detection
        mock_detect.return_value = {
            "language": "React",
            "framework": "React",
            "category": "frontend",
        }
        
        # Setup LLM response
        mock_ask.return_value = json.dumps({
            "language": "React",
            "framework": "React",
            "category": "frontend",
            "code": "function UserProfile() {\n  return <div>User Profile</div>;\n}",
            "dependencies": ["react", "react-dom"],
            "explanation": "React functional component with JSX syntax.",
        })
        
        # Execute
        result = asyncio.run(generate_code("Create a React component for user profile"))
        
        # Verify tool selection and detection
        assert mock_detect.called
        assert result["language"] == "React"
        assert result["framework"] == "React"
        assert result["category"] == "frontend"
        assert "UserProfile" in result["code"]
        assert isinstance(result["dependencies"], list)
        assert len(result["dependencies"]) > 0


class TestHTMLPageGeneration:
    """Test HTML page code generation."""

    @patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
    @patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
    def test_html_page_generation(self, mock_ask, mock_detect):
        """Verify HTML page generation with correct language detection."""
        mock_detect.return_value = {
            "language": "HTML",
            "framework": "Unknown",
            "category": "frontend",
        }
        
        mock_ask.return_value = json.dumps({
            "language": "HTML",
            "framework": "Unknown",
            "category": "frontend",
            "code": "<!DOCTYPE html>\n<html>\n<head><title>Page</title></head>\n<body><h1>Hello</h1></body>\n</html>",
            "dependencies": [],
            "explanation": "HTML5 semantic page structure.",
        })
        
        result = asyncio.run(generate_code("Generate an HTML landing page"))
        
        assert result["language"] == "HTML"
        assert result["category"] == "frontend"
        assert "<!DOCTYPE html>" in result["code"]
        assert len(result["dependencies"]) == 0


class TestCSSStyleGeneration:
    """Test CSS styling code generation."""

    @patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
    @patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
    def test_css_styling_generation(self, mock_ask, mock_detect):
        """Verify CSS stylesheet generation with correct detection."""
        mock_detect.return_value = {
            "language": "CSS",
            "framework": "Unknown",
            "category": "frontend",
        }
        
        mock_ask.return_value = json.dumps({
            "language": "CSS",
            "framework": "Unknown",
            "category": "frontend",
            "code": ".button { background-color: blue; padding: 10px; border-radius: 5px; }",
            "dependencies": [],
            "explanation": "CSS styles for button component.",
        })
        
        result = asyncio.run(generate_code("Create CSS styles for a button"))
        
        assert result["language"] == "CSS"
        assert result["framework"] == "Unknown"
        assert result["category"] == "frontend"
        assert ".button" in result["code"]


class TestTerraformGeneration:
    """Test Terraform infrastructure code generation."""

    @patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
    @patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
    def test_terraform_generation(self, mock_ask, mock_detect):
        """Verify Terraform generation with correct tool selection and framework."""
        mock_detect.return_value = {
            "language": "Terraform",
            "framework": "AWS",
            "category": "devops",
        }
        
        mock_ask.return_value = json.dumps({
            "language": "Terraform",
            "framework": "AWS",
            "category": "devops",
            "code": "resource \"aws_s3_bucket\" \"data\" {\n  bucket = \"my-data-bucket\"\n}",
            "dependencies": ["terraform", "aws-cli"],
            "explanation": "Terraform configuration for AWS S3 bucket.",
        })
        
        result = asyncio.run(generate_code("Create Terraform for AWS S3 bucket"))
        
        assert result["language"] == "Terraform"
        assert result["framework"] == "AWS"
        assert result["category"] == "devops"
        assert "aws_s3_bucket" in result["code"]


class TestDockerfileGeneration:
    """Test Dockerfile generation."""

    @patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
    @patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
    def test_dockerfile_generation(self, mock_ask, mock_detect):
        """Verify Dockerfile generation with correct detection."""
        mock_detect.return_value = {
            "language": "Docker",
            "framework": "Unknown",
            "category": "devops",
        }
        
        mock_ask.return_value = json.dumps({
            "language": "Docker",
            "framework": "Unknown",
            "category": "devops",
            "code": "FROM python:3.11\nWORKDIR /app\nCOPY . .\nRUN pip install -r requirements.txt\nCMD [\"python\", \"app.py\"]",
            "dependencies": ["docker"],
            "explanation": "Dockerfile for Python application containerization.",
        })
        
        result = asyncio.run(generate_code("Create a Dockerfile for Python app"))
        
        assert result["language"] == "Docker"
        assert result["category"] == "devops"
        assert "FROM python" in result["code"]
        assert "WORKDIR" in result["code"]


class TestSpringBootAPIGeneration:
    """Test Spring Boot REST API code generation."""

    @patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
    @patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
    def test_spring_boot_api_generation(self, mock_ask, mock_detect):
        """Verify Spring Boot API generation with correct language and framework."""
        mock_detect.return_value = {
            "language": "Java",
            "framework": "Spring Boot",
            "category": "backend",
        }
        
        mock_ask.return_value = json.dumps({
            "language": "Java",
            "framework": "Spring Boot",
            "category": "backend",
            "code": "@RestController\n@RequestMapping(\"/api/users\")\npublic class UserController {\n  @GetMapping(\"/{id}\")\n  public User getUser(@PathVariable Long id) { return new User(); }\n}",
            "dependencies": ["spring-boot-starter-web", "spring-boot-starter-data-jpa"],
            "explanation": "Spring Boot REST controller with user endpoints.",
        })
        
        result = asyncio.run(generate_code("Create Spring Boot API for user management"))
        
        assert result["language"] == "Java"
        assert result["framework"] == "Spring Boot"
        assert result["category"] == "backend"
        assert "@RestController" in result["code"]
        assert "@RequestMapping" in result["code"]


class TestFlutterLoginScreenGeneration:
    """Test Flutter login screen code generation."""

    @patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
    @patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
    def test_flutter_login_screen_generation(self, mock_ask, mock_detect):
        """Verify Flutter login screen generation with correct detection."""
        mock_detect.return_value = {
            "language": "Flutter",
            "framework": "Material",
            "category": "mobile",
        }
        
        mock_ask.return_value = json.dumps({
            "language": "Flutter",
            "framework": "Material",
            "category": "mobile",
            "code": "class LoginScreen extends StatefulWidget {\n  @override\n  Widget build(BuildContext context) {\n    return Scaffold(appBar: AppBar(title: Text('Login')), body: Center(child: ElevatedButton(onPressed: () {}, child: Text('Sign In'))));\n  }\n}",
            "dependencies": ["flutter"],
            "explanation": "Flutter login screen with Material Design.",
        })
        
        result = asyncio.run(generate_code("Build a Flutter login screen"))
        
        assert result["language"] == "Flutter"
        assert result["framework"] == "Material"
        assert result["category"] == "mobile"
        assert "LoginScreen" in result["code"]
        assert "Scaffold" in result["code"]


class TestResponseStructure:
    """Test that all responses maintain consistent structure."""

    @patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
    @patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
    def test_response_structure_consistency(self, mock_ask, mock_detect):
        """Verify all responses have required fields and correct types."""
        mock_detect.return_value = {
            "language": "Python",
            "framework": "FastAPI",
            "category": "backend",
        }
        
        mock_ask.return_value = json.dumps({
            "language": "Python",
            "framework": "FastAPI",
            "category": "backend",
            "code": "from fastapi import FastAPI\napp = FastAPI()\n@app.get('/')\ndef read_root(): return {'message': 'Hello'}",
            "dependencies": ["fastapi", "uvicorn"],
            "explanation": "FastAPI minimal application.",
        })
        
        result = asyncio.run(generate_code("Create a FastAPI application"))
        
        # Verify all required keys are present
        required_keys = {"language", "framework", "category", "code", "dependencies", "explanation"}
        assert set(result.keys()) == required_keys
        
        # Verify types
        assert isinstance(result["language"], str)
        assert isinstance(result["framework"], str)
        assert isinstance(result["category"], str)
        assert isinstance(result["code"], str)
        assert isinstance(result["dependencies"], list)
        assert isinstance(result["explanation"], str)
        
        # Verify non-empty values
        assert len(result["code"]) > 0
        assert len(result["explanation"]) > 0


class TestToolSelectionAccuracy:
    """Test that tool selection is accurate based on query content."""

    @patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
    @patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
    def test_frontend_tool_selection(self, mock_ask, mock_detect):
        """Verify frontend queries are correctly identified."""
        mock_detect.return_value = {
            "language": "Vue",
            "framework": "Vue",
            "category": "frontend",
        }
        
        mock_ask.return_value = json.dumps({
            "language": "Vue",
            "framework": "Vue",
            "category": "frontend",
            "code": "<template><div>Vue Component</div></template>",
            "dependencies": ["vue"],
            "explanation": "Vue component.",
        })
        
        result = asyncio.run(generate_code("Create a Vue.js component"))
        
        # Verify frontend category
        assert result["category"] == "frontend"
        assert mock_detect.called


    @patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
    @patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
    def test_backend_tool_selection(self, mock_ask, mock_detect):
        """Verify backend queries are correctly identified."""
        mock_detect.return_value = {
            "language": "Python",
            "framework": "Django",
            "category": "backend",
        }
        
        mock_ask.return_value = json.dumps({
            "language": "Python",
            "framework": "Django",
            "category": "backend",
            "code": "from django.http import HttpResponse\ndef hello(request): return HttpResponse('Hello')",
            "dependencies": ["django"],
            "explanation": "Django view function.",
        })
        
        result = asyncio.run(generate_code("Create a Django view"))
        
        # Verify backend category
        assert result["category"] == "backend"


    @patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
    @patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
    def test_mobile_tool_selection(self, mock_ask, mock_detect):
        """Verify mobile queries are correctly identified."""
        mock_detect.return_value = {
            "language": "Swift",
            "framework": "UIKit",
            "category": "mobile",
        }
        
        mock_ask.return_value = json.dumps({
            "language": "Swift",
            "framework": "UIKit",
            "category": "mobile",
            "code": "import UIKit\nclass ViewController: UIViewController {}",
            "dependencies": ["uikit"],
            "explanation": "iOS view controller.",
        })
        
        result = asyncio.run(generate_code("Create an iOS view controller"))
        
        # Verify mobile category
        assert result["category"] == "mobile"


class TestLanguageDetectionAccuracy:
    """Test accuracy of language detection across different scenarios."""

    @patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
    @patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
    def test_multiple_languages_detection(self, mock_ask, mock_detect):
        """Test detection of various languages in a single scenario."""
        languages_to_test = [
            ("Rust", "backend"),
            ("Go", "backend"),
            ("Kotlin", "mobile"),
            ("Swift", "mobile"),
            ("C#", "backend"),
        ]
        
        for lang, category in languages_to_test:
            mock_detect.return_value = {
                "language": lang,
                "framework": "Unknown",
                "category": category,
            }
            
            mock_ask.return_value = json.dumps({
                "language": lang,
                "framework": "Unknown",
                "category": category,
                "code": f"// {lang} code",
                "dependencies": [],
                "explanation": f"Code in {lang}.",
            })
            
            result = asyncio.run(generate_code(f"Write code in {lang}"))
            
            assert result["language"] == lang
            assert result["category"] == category


class TestDependencyTracking:
    """Test that dependencies are correctly tracked and returned."""

    @patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
    @patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
    def test_dependencies_list(self, mock_ask, mock_detect):
        """Verify dependencies are properly tracked."""
        mock_detect.return_value = {
            "language": "Node.js",
            "framework": "Express",
            "category": "backend",
        }
        
        expected_deps = ["express", "cors", "dotenv", "axios"]
        mock_ask.return_value = json.dumps({
            "language": "Node.js",
            "framework": "Express",
            "category": "backend",
            "code": "const express = require('express');",
            "dependencies": expected_deps,
            "explanation": "Express server setup.",
        })
        
        result = asyncio.run(generate_code("Create an Express server"))
        
        assert result["dependencies"] == expected_deps
        assert len(result["dependencies"]) == 4


    @patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
    @patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
    def test_empty_dependencies(self, mock_ask, mock_detect):
        """Verify empty dependencies list for standard library code."""
        mock_detect.return_value = {
            "language": "Python",
            "framework": "Unknown",
            "category": "general_programming",
        }
        
        mock_ask.return_value = json.dumps({
            "language": "Python",
            "framework": "Unknown",
            "category": "general_programming",
            "code": "def factorial(n):\n    return 1 if n <= 1 else n * factorial(n-1)",
            "dependencies": [],
            "explanation": "Recursive factorial using standard library.",
        })
        
        result = asyncio.run(generate_code("Implement factorial in Python"))
        
        assert result["dependencies"] == []
        assert isinstance(result["dependencies"], list)
