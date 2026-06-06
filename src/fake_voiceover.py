from manim import Scene


class FakeVoiceoverScene(Scene):
    class Tracking:
        def __init__(self, duration):
            self.duration = duration

    def set_speech_service(self, service):
        pass

    def voiceover(self, text):
        estimated_time = (
            len(text.split()) * 60 / 140
        )  # average speaking speed is 140 wpm
        with open("transcript.txt", "a") as f:
            f.write(f"({estimated_time:.2f}) {text}\n")

        start_time = self.renderer.time

        class DummyContextManager:
            def __enter__(self_):
                return self.Tracking(estimated_time)

            def __exit__(self_, exc_type, exc_val, exc_tb):
                remaining_time = start_time + estimated_time - self.renderer.time
                if remaining_time > 0:
                    self.wait(remaining_time)
                return False

        return DummyContextManager()
