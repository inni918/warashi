import sys
import unittest
from unittest.mock import Mock, patch

import numpy as np

from src.open_llm_vtuber.asr.asr_factory import ASRFactory
from src.open_llm_vtuber.config_manager import ASRConfig


class TestMLXWhisperASR(unittest.TestCase):
    def test_transcribes_mono_samples_with_selected_model(self):
        config = ASRConfig(
            asr_model="mlx_whisper",
            mlx_whisper={"model_path": "models/whisper", "language": "zh"},
        )
        audio = np.zeros(16000, dtype=np.float32)
        mlx = Mock()
        mlx.transcribe.return_value = {"text": " 你好 "}
        with patch.dict(sys.modules, mlx_whisper=mlx):
            engine = ASRFactory.get_asr_system(
                config.asr_model, **config.mlx_whisper.model_dump()
            )
            self.assertEqual(engine.transcribe_np(audio), "你好")
        mlx.transcribe.assert_called_once_with(
            audio, path_or_hf_repo="models/whisper", language="zh"
        )

    def test_missing_dependency_fails_during_setup_for_startup_fallback(self):
        config = ASRConfig(asr_model="mlx_whisper")
        with patch.dict(sys.modules, mlx_whisper=None), self.assertRaises(ImportError):
            ASRFactory.get_asr_system(
                config.asr_model, **config.mlx_whisper.model_dump()
            )
