"""
model_database.py
"""

MODELS = {

    # -------------------------
    # CHAT MODELS
    # -------------------------

    "Llama 3 8B": {
        "category": "chat",
        "min_ram": 16,
        "min_vram": 8,
        "estimated_memory": 8
    },

    "Qwen 14B": {
        "category": "chat",
        "min_ram": 32,
        "min_vram": 12,
        "estimated_memory": 14
    },

    "DeepSeek 32B": {
        "category": "chat",
        "min_ram": 64,
        "min_vram": 24,
        "estimated_memory": 32
    },

    "Llama 70B": {
        "category": "chat",
        "min_ram": 128,
        "min_vram": 48,
        "estimated_memory": 70
    },

    # -------------------------
    # CODING
    # -------------------------

    "DeepSeek-Coder": {
        "category": "coding",
        "min_ram": 32,
        "min_vram": 12,
        "estimated_memory": 16
    },

    "Qwen-Coder": {
        "category": "coding",
        "min_ram": 32,
        "min_vram": 12,
        "estimated_memory": 14
    },

    # -------------------------
    # IMAGE MODELS
    # -------------------------

    "SDXL": {
        "category": "image",
        "min_ram": 16,
        "min_vram": 8,
        "estimated_memory": 8
    },

    "FLUX": {
        "category": "image",
        "min_ram": 32,
        "min_vram": 16,
        "estimated_memory": 16
    },

    # -------------------------
    # SPEECH
    # -------------------------

    "Whisper Large": {
        "category": "speech",
        "min_ram": 16,
        "min_vram": 8,
        "estimated_memory": 10
    },

    # -------------------------
    # VIDEO
    # -------------------------

    "CogVideoX": {
        "category": "video",
        "min_ram": 64,
        "min_vram": 24,
        "estimated_memory": 32
    }
}
