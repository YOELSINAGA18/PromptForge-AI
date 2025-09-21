import random

class PromptGenerator:
    def __init__(self):
        self.canned_responses = {
            "a futuristic city": "a sprawling neo-futuristic megacity, illuminated by bioluminescent flora and towering holographic advertisements, nestled beneath a perpetually twilight sky, with sleek mag-lev trains weaving between colossal, arcology-style skyscrapers.",
            "a heroic quest": "A classic high-fantasy epic quest where a reluctant young hero from a small, forgotten village must journey across treacherous, monster-infested lands to retrieve a legendary artifact, the Sunstone of Eldoria, which is the only hope to push back the encroaching eternal darkness threatening to consume the kingdom."
        }
        self.environmental_contexts = [
            "The air is thick with the smell of rain and ozone.",
            "A gentle, warm breeze carries the scent of blooming night flowers.",
            "The ground is covered in a thick layer of shimmering, otherworldly dust.",
            "The scene is bathed in the ethereal glow of a twin-mooned night.",
            "A constant, low hum of powerful machinery resonates through the air."
        ]
        self.styles = [
            "in the style of a hyper-realistic cinematic photograph, shot on an Arri Alexa with an anamorphic lens.",
            "with a whimsical Studio Ghibli-esque animation style, rendered in soft pastels with delicate line work.",
            "in a gritty, cyberpunk noir aesthetic reminiscent of Ridley Scott's Blade Runner.",
            "as a vibrant, psychedelic painting with swirling colors and surreal imagery.",
            "in the style of a classic oil painting by Rembrandt, with dramatic chiaroscuro lighting."
        ]
        self.compositions = [
            "The composition is a wide-angle establishing shot, emphasizing the scale of the environment.",
            "The shot is an intimate, shallow depth-of-field close-up, focusing on a single detail.",
            "A dramatic Dutch angle is used to create a sense of unease and disorientation.",
            "The perspective is a worm's-eye view, making the subject appear powerful and imposing.",
            "The rule of thirds is employed to create a balanced and visually appealing composition."
        ]
        self.lightings = [
            "The scene is lit by the warm, gentle glow of the golden hour.",
            "Harsh, direct overhead lighting creates stark shadows and a sense of drama.",
            "Cool, ethereal moonlight filters through the clouds, casting a mysterious pallor.",
            "Volumetric god rays pierce through the gloom, illuminating particles in the air.",
            "The only light source is the flickering, unreliable neon of a nearby sign."
        ]
        self.color_palettes = [
            "The color palette is dominated by desaturated, post-apocalyptic earth tones.",
            "A vibrant, triadic color scheme of fuchsia, cyan, and yellow creates a psychedelic feel.",
            "The scene uses a monochromatic palette, exploring shades of a single color.",
            "A complementary color scheme of orange and blue creates high contrast and visual tension.",
            "The colors are muted and soft, reminiscent of a faded vintage photograph."
        ]
        self.textures = [
            "Every surface is rendered with extreme detail, from the rough, weathered concrete to the polished, reflective chrome.",
            "A soft, dreamlike filter is applied, smoothing out textures for a less realistic, more artistic feel.",
            "The textures are gritty and tactile, with visible grain and imperfections.",
            "Surfaces are slick and wet, reflecting the ambient light.",
            "The materials are a mix of organic and synthetic, with shimmering silk alongside hard, cold steel."
        ]
        self.actions = [
            "A central character is captured mid-stride, exuding a sense of purpose and determination.",
            "The scene is one of quiet contemplation, with a character gazing thoughtfully into the distance.",
            "There is a dynamic interplay between two characters, their body language suggesting a heated argument.",
            "A character is shown in a moment of pure, unadulterated joy, their face lit up with a smile.",
            "The main figure is poised for action, muscles tensed, ready to spring into motion."
        ]
        self.technical_specs = [
            "Rendered in ultra-high 8K resolution with a 21:9 aspect ratio.",
            "Output as a 16:9 aspect ratio, 4K resolution image.",
            "The final output should be a short, looping animation in GIF format.",
            "Generate a JSON object containing the descriptive text.",
            "The text should be formatted as a markdown file with appropriate headers."
        ]
        self.negative_prompts = [
            "--no blurry, out-of-focus, or poorly rendered elements.",
            "--exclude any modern or contemporary objects.",
            "--avoid oversaturation and unrealistic color grading.",
            "--no text, watermarks, or signatures.",
            "--ensure anatomical correctness and avoid common AI-generated hand deformities."
        ]
        self.refinements = [
            "If the concept is ambiguous, lean towards a more fantastical interpretation.",
            "Iterate on the lighting to enhance the emotional impact of the scene.",
            "Feel free to experiment with the color palette to create a more unique and memorable image.",
            "If the character's expression is not specified, generate three variations with different emotions.",
            "Pay close attention to the details of the background to create a rich and immersive world."
        ]


    def generate(self, idea):
        """
        Generates a fully detailed prompt from a simple idea, covering all 11 steps.
        """
        idea = idea.lower()
        base_prompt = self.canned_responses.get(idea, f"A detailed, evocative, and creative description of: {idea}")

        context = random.choice(self.environmental_contexts)
        style = random.choice(self.styles)
        composition = random.choice(self.compositions)
        lighting = random.choice(self.lightings)
        color_palette = random.choice(self.color_palettes)
        texture = random.choice(self.textures)
        action = random.choice(self.actions)
        specs = random.choice(self.technical_specs)
        negative = random.choice(self.negative_prompts)
        refinement = random.choice(self.refinements)

        return (f"{base_prompt} {context} {style} {composition} {lighting} {color_palette} "
                f"{texture} {action} {specs} {negative} {refinement}")
