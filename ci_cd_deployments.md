# CI/CD Deployment Pipeline

| Environment | Trigger | Branch/Tag | Resource Prefix | Auto/Manual |
|-------------|---------|------------|-----------------|-------------|
| **Dev** | PR to dev | any → dev | `pr_{number}_` | Auto |
| **Dev** | Push to dev | dev | (empty) | Auto |
| **Test** | Push | test | (empty) | Auto |
| **Test** | RC Tag | `rc-*` | (empty) | Auto |
| **Prod** | Manual | main | (empty) | Manual |