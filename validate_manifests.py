from pathlib import Path
import yaml

root = Path(__file__).parent
deployment = yaml.safe_load((root / "manifests/deployment.yaml").read_text())
service = yaml.safe_load((root / "manifests/service.yaml").read_text())
labels = deployment["spec"]["template"]["metadata"]["labels"]
selector = service["spec"]["selector"]
container = deployment["spec"]["template"]["spec"]["containers"][0]
readiness = container["readinessProbe"]["initialDelaySeconds"]
liveness = container["livenessProbe"]["initialDelaySeconds"]
assert all(labels.get(key) == value for key, value in selector.items()), "Service selector does not match Pod labels"
assert deployment["spec"]["selector"]["matchLabels"] == labels, "Deployment selector does not match Pod labels"
assert readiness >= 40, "Readiness delay must allow the 40-second model load"
assert liveness > readiness, "Liveness should start after readiness during model startup"
print("PASS: both manifests are valid YAML")
print(f"PASS: Service selector {selector} matches Pod labels {labels}")
print(f"PASS: readiness initialDelaySeconds={readiness}; liveness initialDelaySeconds={liveness}")
