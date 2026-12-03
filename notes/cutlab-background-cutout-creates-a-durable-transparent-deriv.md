---
title: CutLab background cutout creates a durable transparent derivative asset
tags: cutlab, cutout, onnx, assets, qa
project: CutLab
agent: codex
confidence: high
created: 2026-09-22
updated: 2026-09-22
---

CutLab still-image background removal runs as a durable local job, using an adapted U2-Net ONNX engine inside CutLab instead of importing Mirage Studio at runtime. It creates a separate transparent PNG, registers it through add_asset, and exposes the action in Media. Verify alpha range and live job completion.
