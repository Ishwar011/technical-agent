import asyncio
import json
from unittest.mock import AsyncMock, patch

import pytest

from tools.generate_code import generate_code


@patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
@patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
def test_react_tailwind(mock_ask, mock_detect):
    """Test code generation for React + Tailwind."""
    mock_detect.return_value = {
        "language": "React",
        "framework": "Tailwind CSS",
        "category": "frontend",
    }
    mock_ask.return_value = json.dumps({
        "language": "React",
        "framework": "Tailwind CSS",
        "category": "frontend",
        "code": "import React from 'react';\n\nexport default function LoginPage() {\n  return (\n    <div className='flex items-center justify-center min-h-screen bg-gray-100'>\n      <form className='bg-white p-8 rounded shadow-md w-full max-w-md'>\n        <input className='w-full p-2 mb-4 border rounded' type='email' placeholder='Email' />\n        <input className='w-full p-2 mb-4 border rounded' type='password' placeholder='Password' />\n        <button className='w-full bg-blue-500 text-white p-2 rounded'>Login</button>\n      </form>\n    </div>\n  );\n}",
        "dependencies": ["react", "tailwindcss"],
        "explanation": "React login page with Tailwind CSS styling and responsive design.",
    })
    out = asyncio.run(generate_code("Create a React login page using Tailwind"))
    assert out["language"] == "React"
    assert out["framework"] == "Tailwind CSS"
    assert out["category"] == "frontend"
    assert "LoginPage" in out["code"]
    assert out["explanation"] != ""
    assert len(out["dependencies"]) > 0


@patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
@patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
def test_spring_boot_api(mock_ask, mock_detect):
    """Test code generation for Spring Boot REST API."""
    mock_detect.return_value = {
        "language": "Java",
        "framework": "Spring Boot",
        "category": "backend",
    }
    mock_ask.return_value = json.dumps({
        "language": "Java",
        "framework": "Spring Boot",
        "category": "backend",
        "code": "@RestController\n@RequestMapping(\"/api/users\")\npublic class UserController {\n  @GetMapping\n  public List<User> getAllUsers() {\n    return userService.findAll();\n  }\n  @PostMapping\n  public User createUser(@RequestBody User user) {\n    return userService.save(user);\n  }\n}",
        "dependencies": ["spring-boot-starter-web", "spring-boot-starter-data-jpa"],
        "explanation": "Spring Boot REST API controller with basic CRUD operations.",
    })
    out = asyncio.run(generate_code("Create a Spring Boot REST API endpoint"))
    assert out["language"] == "Java"
    assert out["framework"] == "Spring Boot"
    assert out["category"] == "backend"
    assert "@RestController" in out["code"]
    assert out["explanation"] != ""


@patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
@patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
def test_flutter_login_screen(mock_ask, mock_detect):
    """Test code generation for Flutter login screen."""
    mock_detect.return_value = {
        "language": "Flutter",
        "framework": "Material",
        "category": "mobile",
    }
    mock_ask.return_value = json.dumps({
        "language": "Flutter",
        "framework": "Material",
        "category": "mobile",
        "code": "import 'package:flutter/material.dart';\n\nclass LoginScreen extends StatefulWidget {\n  @override\n  _LoginScreenState createState() => _LoginScreenState();\n}\n\nclass _LoginScreenState extends State<LoginScreen> {\n  final _emailController = TextEditingController();\n  final _passwordController = TextEditingController();\n\n  @override\n  Widget build(BuildContext context) {\n    return Scaffold(\n      appBar: AppBar(title: Text('Login')),\n      body: Center(\n        child: Column(children: [TextField(controller: _emailController), TextField(controller: _passwordController), ElevatedButton(onPressed: () {}, child: Text('Login'))]),\n      ),\n    );\n  }\n}",
        "dependencies": ["flutter"],
        "explanation": "Flutter login screen with Material Design.",
    })
    out = asyncio.run(generate_code("Create a Flutter login screen"))
    assert out["language"] == "Flutter"
    assert out["framework"] == "Material"
    assert out["category"] == "mobile"
    assert "LoginScreen" in out["code"]
    assert out["explanation"] != ""


@patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
@patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
def test_terraform_aws_ec2(mock_ask, mock_detect):
    """Test code generation for Terraform AWS EC2."""
    mock_detect.return_value = {
        "language": "Terraform",
        "framework": "AWS",
        "category": "devops",
    }
    mock_ask.return_value = json.dumps({
        "language": "Terraform",
        "framework": "AWS",
        "category": "devops",
        "code": "resource \"aws_instance\" \"web\" {\n  ami           = \"ami-0c55b159cbfafe1f0\"\n  instance_type = \"t2.micro\"\n\n  tags = {\n    Name = \"WebServer\"\n  }\n}\n\noutput \"instance_ip\" {\n  value = aws_instance.web.public_ip\n}",
        "dependencies": ["terraform", "aws-provider"],
        "explanation": "Terraform configuration for AWS EC2 instance.",
    })
    out = asyncio.run(generate_code("Generate Terraform code for AWS EC2"))
    assert out["language"] == "Terraform"
    assert out["framework"] == "AWS"
    assert out["category"] == "devops"
    assert "aws_instance" in out["code"]
    assert out["explanation"] != ""


@patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
@patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
def test_dockerfile_fastapi(mock_ask, mock_detect):
    """Test code generation for Dockerfile FastAPI."""
    mock_detect.return_value = {
        "language": "Python",
        "framework": "FastAPI",
        "category": "backend",
    }
    mock_ask.return_value = json.dumps({
        "language": "Python",
        "framework": "FastAPI",
        "category": "backend",
        "code": "FROM python:3.11-slim\nWORKDIR /app\nCOPY requirements.txt .\nRUN pip install -r requirements.txt\nCOPY . .\nCMD [\"uvicorn\", \"main:app\", \"--host\", \"0.0.0.0\", \"--port\", \"8000\"]",
        "dependencies": ["fastapi", "uvicorn", "docker"],
        "explanation": "Dockerfile for running a FastAPI application.",
    })
    out = asyncio.run(generate_code("Write a Dockerfile for a FastAPI app"))
    assert out["language"] == "Python"
    assert out["framework"] == "FastAPI"
    assert out["category"] == "backend"
    assert "FROM python" in out["code"]
    assert "uvicorn" in out["code"]


@patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
@patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
def test_python_binary_search(mock_ask, mock_detect):
    """Test code generation for Python binary search."""
    mock_detect.return_value = {
        "language": "Python",
        "framework": "None",
        "category": "general_programming",
    }
    mock_ask.return_value = json.dumps({
        "language": "Python",
        "framework": "None",
        "category": "general_programming",
        "code": "def binary_search(arr, target):\n    \"\"\"Perform binary search on a sorted array.\"\"\"\n    left, right = 0, len(arr) - 1\n    while left <= right:\n        mid = (left + right) // 2\n        if arr[mid] == target:\n            return mid\n        elif arr[mid] < target:\n            left = mid + 1\n        else:\n            right = mid - 1\n    return -1\n\narr = [1, 3, 5, 7, 9, 11]\nprint(binary_search(arr, 7))",
        "dependencies": [],
        "explanation": "Binary search implementation with O(log n) complexity.",
    })
    out = asyncio.run(generate_code("Implement binary search in Python"))
    assert out["language"] == "Python"
    assert out["framework"] == "None"
    assert out["category"] == "general_programming"
    assert "binary_search" in out["code"]
    assert out["explanation"] != ""


@patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
@patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
def test_fallback_missing_framework(mock_ask, mock_detect):
    """Test fallback when detect_technology returns missing framework."""
    mock_detect.return_value = {
        "language": "JavaScript",
        "framework": "Unknown",
        "category": "frontend",
    }
    mock_ask.return_value = json.dumps({
        "language": "JavaScript",
        "framework": "React",
        "category": "frontend",
        "code": "const HelloWorld = () => <h1>Hello</h1>;\nexport default HelloWorld;",
        "dependencies": ["react"],
        "explanation": "Simple React component.",
    })
    out = asyncio.run(generate_code("Create a JavaScript component"))
    assert out["language"] == "JavaScript"
    assert out["code"] != ""
    assert out["explanation"] != ""


@patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
@patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
def test_fallback_ask_llm_invalid_json(mock_ask, mock_detect):
    """Test fallback when ask_llm returns invalid JSON."""
    mock_detect.return_value = {
        "language": "Python",
        "framework": "Flask",
        "category": "backend",
    }
    mock_ask.return_value = "This is not valid JSON { broken }"
    out = asyncio.run(generate_code("Create a Flask app"))
    # Should still return a valid structure with detected values
    assert out["language"] == "Python"
    assert out["framework"] == "Flask"
    assert out["category"] == "backend"
    assert out["code"] != ""
    assert "did not return valid json" in out["explanation"].lower()


@patch("tools.generate_code.detect_technology", new_callable=AsyncMock)
@patch("tools.generate_code.ask_llm", new_callable=AsyncMock)
def test_required_fields_present(mock_ask, mock_detect):
    """Test that generate_code returns all required fields."""
    mock_detect.return_value = {
        "language": "Go",
        "framework": "Gin",
        "category": "backend",
    }
    mock_ask.return_value = json.dumps({
        "language": "Go",
        "framework": "Gin",
        "category": "backend",
        "code": "package main\nimport \"github.com/gin-gonic/gin\"\nfunc main() {\n  r := gin.Default()\n  r.GET(\"/hello\", func(c *gin.Context) {\n    c.JSON(200, gin.H{\"message\": \"hello\"})\n  })\n  r.Run()\n}",
        "dependencies": ["gin"],
        "explanation": "Go REST API using Gin framework.",
    })
    out = asyncio.run(generate_code("Create a Go REST API"))
    # Verify all required fields are present
    assert "language" in out
    assert "framework" in out
    assert "category" in out
    assert "code" in out
    assert "dependencies" in out
    assert "explanation" in out
    # Verify types
    assert isinstance(out["language"], str)
    assert isinstance(out["framework"], str)
    assert isinstance(out["category"], str)
    assert isinstance(out["code"], str)
    assert isinstance(out["dependencies"], list)
    assert isinstance(out["explanation"], str)