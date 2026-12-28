from collections.abc import Callable

import numpy as np

from .asr_interface import ASRInterface


class VoiceRecognition(ASRInterface):
    """Transcribe 16 kHz mono samples with MLX Whisper on Apple silicon."""

    def __init__(
        self,
        transcribe: Callable[..., dict],
        model_path: str,
        language: str | None = None,
    ) -> None:
        self._transcribe = transcribe
        self.model_path = model_path
        self.language = language or None

    def transcribe_np(self, audio: np.ndarray) -> str:
        result = self._transcribe(
            audio, path_or_hf_repo=self.model_path, language=self.language
        )
        return result["text"].strip()
