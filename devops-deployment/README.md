# DevOps & Deployment Scripts

This directory contains CI/CD workflows, Docker configurations, and deployment automation scripts extracted from blog posts.

## Scripts

### 🚀 `github-actions-cicd.yml`
**Source:** `setting-up-ci-cd-with-github-actions.md`

Complete CI/CD pipeline for FastAPI backend and React frontend with Docker integration.

**Features:**
- Multi-job workflow with dependencies
- Docker image building and testing
- Security scanning with Trivy
- Automated deployment to Docker Hub
- Notification system for success/failure
- Branch-specific deployments

**Usage:**
Place in `.github/workflows/` directory of your repository.

**Required Secrets:**
- `DOCKER_USERNAME`: Docker Hub username
- `DOCKER_PASSWORD`: Docker Hub password/token

### 🐳 `fastapi-dockerfile`
**Source:** `setting-up-ci-cd-with-github-actions.md`

Production-ready Dockerfile for FastAPI Python applications.

**Features:**
- Multi-stage build optimization
- Security best practices (non-root user)
- Layer caching optimization
- Health check implementation
- Environment variable handling

**Usage:**
```bash
# Build image
docker build -t fastapi-app -f fastapi-dockerfile .

# Run container
docker run -p 8000:8000 fastapi-app
```

### ⚛️ `react-dockerfile`
**Source:** `setting-up-ci-cd-with-github-actions.md`

Multi-stage Dockerfile for React applications with Nginx.

**Features:**
- Multi-stage build (build + production)
- Nginx configuration for SPA routing
- Security hardening
- Non-root user implementation
- Static asset optimization

**Usage:**
```bash
# Build image
docker build -t react-app -f react-dockerfile .

# Run container
docker run -p 3000:3000 react-app
```

## CI/CD Pipeline Architecture

### Workflow Stages

1. **Code Checkout**
   - Repository code retrieval
   - Git history preservation
   - Branch-specific triggers

2. **Build Stage**
   - Docker image construction
   - Dependency installation
   - Asset compilation

3. **Test Stage**
   - Unit test execution
   - Integration testing
   - Code coverage analysis

4. **Security Stage**
   - Vulnerability scanning
   - Container security analysis
   - Dependency audit

5. **Deploy Stage**
   - Image registry push
   - Production deployment
   - Environment updates

### Parallel Execution

The pipeline optimizes build time through:
- Concurrent job execution
- Docker layer caching
- Conditional job execution
- Artifact sharing between jobs

## Docker Best Practices

### Security Hardening

**Non-root Users:**
```dockerfile
RUN addgroup --system --gid 1001 appgroup \
    && adduser --system --uid 1001 --gid 1001 appuser
USER appuser
```

**Minimal Base Images:**
- Use official slim images
- Alpine Linux for minimal footprint
- Distroless images for production

**Layer Optimization:**
- Copy dependencies first
- Leverage BuildKit features
- Multi-stage builds for size reduction

### Health Checks

**FastAPI Health Check:**
```dockerfile
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1
```

**React Health Check:**
```dockerfile
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:3000 || exit 1
```

## GitHub Actions Features

### Secret Management
- Encrypted secret storage
- Environment-specific secrets
- Dynamic secret injection
- External secret providers

### Matrix Builds
```yaml
strategy:
  matrix:
    node-version: [16, 18, 20]
    python-version: [3.9, 3.10, 3.11]
```

### Conditional Execution
```yaml
if: github.ref == 'refs/heads/main'
```

### Artifact Handling
```yaml
- uses: actions/upload-artifact@v3
  with:
    name: build-artifacts
    path: dist/
```

## Deployment Strategies

### Blue-Green Deployment
- Zero-downtime deployments
- Instant rollback capability
- Production traffic switching

### Rolling Updates
- Gradual instance replacement
- Health check validation
- Automatic rollback on failure

### Canary Releases
- Feature flag integration
- Percentage-based traffic splitting
- Metrics-driven promotion

## Monitoring & Observability

### Application Metrics
- Response time monitoring
- Error rate tracking
- Resource utilization
- Business metrics

### Infrastructure Monitoring
- Container health status
- Resource consumption
- Network performance
- Security events

### Alerting Systems
- Slack/Discord notifications
- Email alerts
- PagerDuty integration
- Custom webhook endpoints

## Environment Management

### Development
- Feature branch builds
- Automated testing
- Code review integration
- Preview deployments

### Staging
- Production-like environment
- Integration testing
- Performance validation
- User acceptance testing

### Production
- Blue-green deployments
- Monitoring integration
- Backup strategies
- Disaster recovery

## Optimization Techniques

### Build Performance
- Docker layer caching
- Dependency caching
- Parallel job execution
- Incremental builds

### Resource Efficiency
- Spot instance usage
- Auto-scaling configurations
- Resource limit enforcement
- Cost monitoring

### Security Scanning
- Container vulnerability scanning
- Dependency audit
- Secret detection
- Compliance checking

## Troubleshooting Guide

### Common Issues

**Build Failures:**
- Check Dockerfile syntax
- Verify dependency versions
- Review build context
- Examine layer caching

**Test Failures:**
- Environment variable setup
- Service dependencies
- Network connectivity
- Test data consistency

**Deployment Issues:**
- Registry authentication
- Image pull failures
- Resource constraints
- Configuration errors

### Debugging Commands

```bash
# Check container logs
docker logs <container_id>

# Inspect image layers
docker history <image_name>

# Debug running container
docker exec -it <container_id> /bin/bash

# View resource usage
docker stats <container_id>
```

## Dependencies

### GitHub Actions
```yaml
actions/checkout@v3
docker/setup-buildx-action@v2
docker/login-action@v2
actions/upload-artifact@v3
```

### Docker Tools
```bash
# Development tools
docker-compose
docker-buildx
hadolint  # Dockerfile linting

# Security tools
trivy
docker-bench-security
```

## Related Resources

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [Container Security Guide](https://sysdig.com/blog/dockerfile-best-practices/)
