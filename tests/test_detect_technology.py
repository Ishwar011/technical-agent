import asyncio
from unittest.mock import AsyncMock, patch

from tools.detect_technology import detect_technology


@patch("tools.detect_technology.ask_llm", new_callable=AsyncMock)
def test_react_tailwind(mock_ask):
    mock_ask.return_value = '{"language": "React", "framework": "Tailwind CSS", "category": "frontend"}'
    out = asyncio.run(detect_technology("Create a React login page using Tailwind"))
    assert out == {"language": "React", "framework": "Tailwind CSS", "category": "frontend"}


@patch("tools.detect_technology.ask_llm", new_callable=AsyncMock)
def test_spring_boot_api(mock_ask):
    mock_ask.return_value = '{"language": "Java", "framework": "Spring Boot", "category": "backend"}'
    out = asyncio.run(detect_technology("Create a Spring Boot REST API endpoint"))
    assert out == {"language": "Java", "framework": "Spring Boot", "category": "backend"}


@patch("tools.detect_technology.ask_llm", new_callable=AsyncMock)
def test_flutter_login_screen(mock_ask):
    mock_ask.return_value = '{"language": "Flutter", "framework": "Material", "category": "mobile"}'
    out = asyncio.run(detect_technology("Create a Flutter login screen"))
    assert out == {"language": "Flutter", "framework": "Material", "category": "mobile"}


@patch("tools.detect_technology.ask_llm", new_callable=AsyncMock)
def test_terraform_aws_ec2(mock_ask):
    mock_ask.return_value = '{"language": "Terraform", "framework": "AWS", "category": "devops"}'
    out = asyncio.run(detect_technology("Generate Terraform code for AWS EC2"))
    assert out == {"language": "Terraform", "framework": "AWS", "category": "devops"}


@patch("tools.detect_technology.ask_llm", new_callable=AsyncMock)
def test_dockerfile_fastapi(mock_ask):
    mock_ask.return_value = '{"language": "Python", "framework": "FastAPI", "category": "backend"}'
    out = asyncio.run(detect_technology("Write a Dockerfile for a FastAPI app"))
    assert out == {"language": "Python", "framework": "FastAPI", "category": "backend"}


@patch("tools.detect_technology.ask_llm", new_callable=AsyncMock)
def test_python_binary_search(mock_ask):
    mock_ask.return_value = '{"language": "Python", "framework": "None", "category": "general_programming"}'
    out = asyncio.run(detect_technology("Implement binary search in Python"))
    assert out == {"language": "Python", "framework": "None", "category": "general_programming"}
