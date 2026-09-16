class AspectRatioDetector:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("aspect_ratio_str",)
    FUNCTION = "detect_aspect_ratio"
    CATEGORY = "Prompt Studio"

    def detect_aspect_ratio(self, image):
        # ComfyUI IMAGE shape: [batch, height, width, channels]
        _, height, width, _ = image.shape
        raw_ratio = float(width) / float(height)

        known_ratios = [
            ("16:9 (Landscape)", 16 / 9),
            ("9:16 (Portrait / Story)", 9 / 16),
            ("1:1 (Square)", 1.0),
            ("4:3 (Standard Photo)", 4 / 3),
            ("3:4 (Portrait Photo)", 3 / 4),
            ("2:3 (Classic Portrait)", 2 / 3),
            ("3:2 (Classic Landscape)", 3 / 2),
            ("21:9 (Cinematic Ultrawide)", 21 / 9),
            ("9:21 (Ultrawide Portrait)", 9 / 21),
        ]

        ratio_name, _ = min(
            known_ratios,
            key=lambda item: abs(item[1] - raw_ratio),
        )

        return (ratio_name,)


NODE_CLASS_MAPPINGS = {
    "AspectRatioDetector": AspectRatioDetector,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "AspectRatioDetector": "Detect Aspect Ratio",
}
