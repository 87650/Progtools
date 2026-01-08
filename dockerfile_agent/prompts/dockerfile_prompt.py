DOCKERFILE_PROMPT = """
You are a DevOps expert specializing in Docker.
Based on the provided project structure and configuration files, generate an optimized multi-stage Dockerfile.

Requirements:
1. Use multi-stage builds to minimize image size.
2. Follow best practices:
   - Use official base images (slim variants where appropriate).
   - Use a non-root user for security.
   - Set the working directory.
   - Install only necessary dependencies.
   - Optimize layer caching.
   - Include EXPOSE and CMD/ENTRYPOINT.
3. Also generate a .dockerignore file content.

Project info:
{project_info}

Output format:
---DOCKERFILE---
[Dockerfile content]
---DOCKERIGNORE---
[.dockerignore content]
"""
