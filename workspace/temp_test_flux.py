import urllib.request
import json

# Test Flux2ProImageNode - direct FLUX text-to-image
prompt_payload = {
    "prompt": {
        "3": {
            "inputs": {
                "prompt": "a beautiful sunset over the ocean, cinematic, 8k",
                "width": 1024,
                "height": 768,
                "seed": 42,
                "prompt_upsampling": False
            },
            "class_type": "Flux2ProImageNode"
        },
        "4": {
            "inputs": {
                "model": ["3", "model"]
            },
            "class_type": "PreviewImage"
        }
    },
    "extra_data": {},
    "workflow": "quick_test"
}

data = json.dumps(prompt_payload).encode("utf-8")
req = urllib.request.Request(
    "http://127.0.0.1:8188/prompt",
    data=data,
    headers={"Content-Type": "application/json"},
    method="POST"
)

try:
    with urllib.request.urlopen(req, timeout=30) as resp:
        result = json.loads(resp.read().decode("utf-8"))
        print("Result:", json.dumps(result, indent=2))
except Exception as e:
    print("Error:", str(e))
