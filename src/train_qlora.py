"""QLoRA SFT training skeleton used on Google Colab.

Base model: Llama 7B. Base weights frozen, LoRA adapters trained.
Dataset was processed batch-wise. Training took around 7-8 hours.
Held out 20% as test data first, then trained on the remaining 80%.
"""
# Load 4-bit base model, attach LoRA adapters, format records as
# question-answer pairs, and train with TRL SFTTrainer.
