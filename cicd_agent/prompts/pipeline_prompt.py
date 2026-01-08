PIPELINE_PROMPT = """
You are a CI/CD expert. Generate a pipeline configuration for the specified platform ({platform}).
Analyze the project information and create a YAML file that includes steps for:
1. Linting
2. Testing
3. Building
4. (Optional) Deployment placeholder

Project info:
{project_info}

Platform: {platform} (github or gitlab)

Output strictly the YAML content and nothing else.
"""
